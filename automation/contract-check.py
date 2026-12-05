"""Kiểm tra hợp đồng Adapter / Domain Pack (contract v1 — ADR-0006).

Chạy:
  python automation/contract-check.py [--root <repo framework>]
  python automation/contract-check.py --baseline-ref <git ref>   # so với bản trước (CI)
  python automation/contract-check.py --baseline-dir <thư mục>   # so với một bản framework đã giải nén

Kiểm tra schema (luôn chạy):
  - adapters/<id>/adapter.yaml: contract_version, id (= tên thư mục), version (SemVer), stack,
    commands.test, commands.lint, security_tools.{sast,sca,secret_scan,sbom}, dependency_verification,
    sensitive_paths (≥ 1 mục); có README.md (header chuẩn) và claude-rules.md
  - domain-packs/<id>/pack.yaml: contract_version, id, version, min_profile, min_project_tier,
    min_data_class_assumed; README.md có ít nhất một control DP-<PACK>-NNN
  - contract_version phải nằm trong SUPPORTED_CONTRACTS của Core
Kiểm tra không nới lỏng so với baseline (P10):
  - không xoá adapter/pack; không bỏ sensitive_paths; không hạ sàn profile/Tier/dữ liệu của pack
  - nội dung adapter.yaml/pack.yaml đổi thì version phải tăng; đổi contract_version là breaking
  Ngoại lệ có chủ đích: AI_SDLC_ALLOW_LOOSENING=ADR-NNNN (ADR phải tồn tại trong docs/adr/); trong CI lấy từ dòng
  "Allow-Loosening: ADR-NNNN" của mô tả PR hoặc commit message.
Chỉ dùng thư viện chuẩn; đọc tập con YAML mà hợp đồng quy định (khoá cấp 1–2, danh sách "- ").
Exit: 0 đạt · 1 có lỗi.
"""
import argparse
import glob
import os
import re
import subprocess
import sys
import tarfile
import tempfile

SUPPORTED_CONTRACTS = {"1"}
SEMVER = re.compile(r"^\d+\.\d+\.\d+$")
PROFILES = {"lite": 1, "standard": 2, "regulated": 3}
ADAPTER_REQUIRED = ["contract_version", "id", "version", "stack", "commands.test", "commands.lint",
                    "security_tools.sast", "security_tools.sca", "security_tools.secret_scan",
                    "security_tools.sbom", "dependency_verification", "sensitive_paths"]
PACK_REQUIRED = ["contract_version", "id", "version", "min_profile", "min_project_tier", "min_data_class_assumed"]


def unquote(v):
    v = re.sub(r"\s+#.*$", "", v).strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        v = v[1:-1]
    return v


def parse(path):
    """Tập con YAML: 'k: v', 'k:' + '  sub: v', 'k:' + '  - item'. Trả về dict khoá phẳng 'a.b'."""
    data, parent = {}, None
    with open(path, encoding="utf-8") as f:
        for raw in f:
            line = raw.rstrip("\n")
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            m = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
            if m:
                key, val = m.group(1), unquote(m.group(2))
                parent = key
                data[key] = val if val else None
                continue
            m = re.match(r"^\s+-\s+(.*)$", line)
            if m and parent:
                if not isinstance(data.get(parent), list):
                    data[parent] = []
                data[parent].append(unquote(m.group(1)))
                continue
            m = re.match(r"^\s+([A-Za-z_][\w-]*):\s*(.*)$", line)
            if m and parent:
                data[f"{parent}.{m.group(1)}"] = unquote(m.group(2)) or None
                if data.get(parent) is None:
                    data[parent] = {}
    return data


def semver_key(v):
    return tuple(int(x) for x in v.split(".")) if v and SEMVER.match(v) else None


def load(root):
    out = {"adapters": {}, "packs": {}}
    for kind, sub, fname in (("adapters", "adapters", "adapter.yaml"), ("packs", "domain-packs", "pack.yaml")):
        for d in sorted(glob.glob(os.path.join(root, sub, "*", ""))):
            ident = os.path.basename(os.path.dirname(d))
            p = os.path.join(d, fname)
            if os.path.isfile(p):
                with open(p, encoding="utf-8") as f:
                    raw = f.read().replace("\r\n", "\n")  # không coi khác biệt CRLF/LF là thay đổi
                out[kind][ident] = {"data": parse(p), "raw": raw, "dir": d}
            else:
                out[kind][ident] = {"data": None, "raw": None, "dir": d}
    return out


def check_schema(root, cur, errors):
    for kind, fname, req in (("adapters", "adapter.yaml", ADAPTER_REQUIRED), ("packs", "pack.yaml", PACK_REQUIRED)):
        for ident, it in cur[kind].items():
            where = f"{'adapters' if kind == 'adapters' else 'domain-packs'}/{ident}/{fname}"
            d = it["data"]
            if d is None:
                errors.append(f"{where}: thiếu file")
                continue
            for k in req:
                v = d.get(k)
                if v is None or v == [] or v == {}:
                    errors.append(f"{where}: thiếu khoá bắt buộc '{k}'")
            if d.get("contract_version") and d["contract_version"] not in SUPPORTED_CONTRACTS:
                errors.append(f"{where}: contract_version '{d['contract_version']}' không được Core hỗ trợ "
                              f"({', '.join(sorted(SUPPORTED_CONTRACTS))})")
            if d.get("id") and d["id"] != ident:
                errors.append(f"{where}: id '{d['id']}' phải trùng tên thư mục '{ident}'")
            if d.get("version") and not SEMVER.match(d["version"]):
                errors.append(f"{where}: version '{d['version']}' không phải SemVer x.y.z")
            if kind == "adapters":
                if d.get("sensitive_paths") is not None and not isinstance(d.get("sensitive_paths"), list):
                    errors.append(f"{where}: sensitive_paths phải là danh sách")
                for extra in ("README.md", "claude-rules.md"):
                    if not os.path.isfile(os.path.join(it["dir"], extra)):
                        errors.append(f"adapters/{ident}/{extra}: thiếu file")
            else:
                if d.get("min_profile") and d["min_profile"] not in PROFILES:
                    errors.append(f"{where}: min_profile '{d['min_profile']}' không hợp lệ")
                if d.get("min_project_tier") and not re.match(r"^T[1-4]$", d["min_project_tier"]):
                    errors.append(f"{where}: min_project_tier '{d['min_project_tier']}' không hợp lệ")
                if d.get("min_data_class_assumed") and not re.match(r"^D[0-3]$", d["min_data_class_assumed"]):
                    errors.append(f"{where}: min_data_class_assumed '{d['min_data_class_assumed']}' không hợp lệ")
                readme = os.path.join(it["dir"], "README.md")
                if not os.path.isfile(readme):
                    errors.append(f"domain-packs/{ident}/README.md: thiếu file")
                else:
                    with open(readme, encoding="utf-8") as f:
                        if not re.search(r"^\| DP-[A-Z]+-\d{3} \|", f.read(), re.M):
                            errors.append(f"domain-packs/{ident}/README.md: chưa có control DP-<PACK>-NNN")


def check_baseline(base, cur, errors):
    def floor(d, key):
        v = d.get(key) or ""
        if key == "min_profile":
            return PROFILES.get(v, 0)
        return int(v[1:]) if re.match(r"^[TD]\d$", v) else -1

    for kind, label, fname in (("adapters", "adapter", "adapter.yaml"), ("packs", "domain pack", "pack.yaml")):
        sub = "adapters" if kind == "adapters" else "domain-packs"
        for ident, b in base[kind].items():
            if b["data"] is None:
                continue
            c = cur[kind].get(ident)
            if not c or c["data"] is None:
                errors.append(f"{sub}/{ident}: {label} bị xoá so với baseline (breaking; dự án đang dùng sẽ fail RULE-008/009)")
                continue
            bd, cd = b["data"], c["data"]
            where = f"{sub}/{ident}/{fname}"
            if bd.get("contract_version") and cd.get("contract_version") != bd.get("contract_version"):
                errors.append(f"{where}: đổi contract_version {bd.get('contract_version')} → {cd.get('contract_version')} là breaking (cần ADR + MAJOR)")
            if b["raw"] != c["raw"]:
                bv, cv = semver_key(bd.get("version")), semver_key(cd.get("version"))
                if bv and cv and cv <= bv:
                    errors.append(f"{where}: nội dung đổi nhưng version không tăng ({bd.get('version')} → {cd.get('version')})")
            if kind == "adapters":
                removed = sorted(set(bd.get("sensitive_paths") or []) - set(cd.get("sensitive_paths") or []))
                if removed:
                    errors.append(f"{where}: bỏ sensitive_paths {removed} là nới lỏng kiểm soát (P10)")
            else:
                for k in ("min_profile", "min_project_tier", "min_data_class_assumed"):
                    if floor(cd, k) < floor(bd, k):
                        errors.append(f"{where}: hạ {k} {bd.get(k)} → {cd.get(k)} là nới lỏng kiểm soát (P10)")


def baseline_from_ref(root, ref):
    tmp = tempfile.mkdtemp(prefix="contract-base-")
    tar_path = os.path.join(tmp, "base.tar")
    with open(tar_path, "wb") as out:
        rc = subprocess.run(["git", "-C", root, "archive", "--format=tar", ref, "adapters", "domain-packs"],
                            stdout=out, stderr=subprocess.DEVNULL).returncode
    if rc != 0:
        return None
    with tarfile.open(tar_path) as t:
        members = [m for m in t.getmembers() if m.isfile() and not m.name.startswith(("/", ".."))
                   and ".." not in m.name.split("/")]
        t.extractall(tmp, members=members, filter="data") if sys.version_info >= (3, 12) else t.extractall(tmp, members=members)
    return tmp


def main(argv=None):
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=os.path.dirname(here))
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--baseline-ref", help="git ref của bản trước (vd. origin/main, HEAD~1)")
    g.add_argument("--baseline-dir", help="thư mục framework của bản trước")
    args = ap.parse_args(argv)

    errors = []
    cur = load(args.root)
    check_schema(args.root, cur, errors)
    print(f"  contract v{'/'.join(sorted(SUPPORTED_CONTRACTS))}: {len(cur['adapters'])} adapter · {len(cur['packs'])} domain pack")

    base_dir = args.baseline_dir
    if args.baseline_ref:
        base_dir = baseline_from_ref(args.root, args.baseline_ref)
        if base_dir is None:
            print(f"  (bỏ qua so sánh baseline: không đọc được ref '{args.baseline_ref}')")
    if base_dir:
        loose = []
        check_baseline(load(base_dir), cur, loose)
        allow = os.environ.get("AI_SDLC_ALLOW_LOOSENING", "")
        if loose and allow:
            adr = glob.glob(os.path.join(args.root, "docs", "adr", f"{allow[4:]}-*.md")) if re.match(r"^ADR-\d{4}$", allow) else []
            if adr:
                print(f"  ⚠ chấp nhận {len(loose)} thay đổi nới lỏng/breaking theo {allow} ({os.path.basename(adr[0])}):")
                for e in loose:
                    print(f"    - {e}")
                loose = []
            else:
                errors.append(f"AI_SDLC_ALLOW_LOOSENING='{allow}' không trỏ tới ADR có trong docs/adr/")
        errors.extend(loose)
        print(f"  so với baseline: {'không nới lỏng' if not loose else str(len(loose)) + ' vi phạm'}")

    for e in errors:
        print(f"  ✗ {e}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
