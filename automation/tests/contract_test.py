"""Self-test cho automation/contract-check.py: hợp đồng thật phải đạt; mỗi vi phạm cài vào phải bị bắt.

Chạy: python automation/tests/contract_test.py   (run-tests.sh gọi script này)
"""
import contextlib
import importlib.util
import io
import os
import re
import shutil
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
spec = importlib.util.spec_from_file_location("contract_check", os.path.join(ROOT, "automation", "contract-check.py"))
cc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cc)
failures = []


def copy_fw(dst):
    for sub in ("adapters", "domain-packs", os.path.join("docs", "adr")):
        shutil.copytree(os.path.join(ROOT, sub), os.path.join(dst, sub))


def edit(root, rel, old, new, count=1):
    p = os.path.join(root, rel)
    with open(p, encoding="utf-8") as f:
        s = f.read()
    assert old in s, (rel, old)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(s.replace(old, new, count))


def case(name, mutate, expect, baseline=False, env=None):
    with tempfile.TemporaryDirectory() as d:
        base, cur = os.path.join(d, "base"), os.path.join(d, "cur")
        copy_fw(base)
        copy_fw(cur)
        mutate(cur)
        argv = ["--root", cur] + (["--baseline-dir", base] if baseline else [])
        old_env = os.environ.get("AI_SDLC_ALLOW_LOOSENING")
        if env is not None:
            os.environ["AI_SDLC_ALLOW_LOOSENING"] = env
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                rc = cc.main(argv)
        finally:
            if env is not None:
                if old_env is None:
                    os.environ.pop("AI_SDLC_ALLOW_LOOSENING", None)
                else:
                    os.environ["AI_SDLC_ALLOW_LOOSENING"] = old_env
        out = buf.getvalue()
    ok = (rc == 0) if expect is None else (rc == 1 and expect in out)
    if not ok:
        failures.append(name)
        print(f"  ✗ {name}: mong đợi {'đạt' if expect is None else repr(expect)}, rc={rc}\n{out}")


def main():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    print("== contract-check.py ==")
    PY, HL = "adapters/python/adapter.yaml", "domain-packs/healthcare/pack.yaml"

    def cur_version(rel):
        with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
            return re.search(r"^version: (\d+\.\d+\.\d+)", f.read(), re.M).group(1)

    PYV = cur_version(PY)

    def bump(root, rel):
        v = cur_version(rel)
        a, b, _ = (int(x) for x in v.split("."))
        edit(root, rel, f"version: {v}", f"version: {a}.{b + 1}.0")

    # hợp đồng thật
    case("hợp đồng thật", lambda r: None, None)
    case("không đổi so với baseline", lambda r: None, None, baseline=True)
    # schema
    case("thiếu sensitive_paths", lambda r: edit(r, PY, "sensitive_paths:", "paths_nhay_cam:"), "thiếu khoá bắt buộc 'sensitive_paths'")
    case("thiếu commands.test", lambda r: edit(r, PY, '  test: "pytest -q"', '  tests: "pytest -q"'), "thiếu khoá bắt buộc 'commands.test'")
    case("id khác thư mục", lambda r: edit(r, PY, "id: python", "id: py"), "phải trùng tên thư mục")
    case("version không phải SemVer", lambda r: edit(r, PY, f"version: {PYV}", "version: 0.2"), "không phải SemVer")
    case("contract_version không hỗ trợ", lambda r: edit(r, PY, "contract_version: 1", "contract_version: 9"), "không được Core hỗ trợ")
    case("thiếu claude-rules.md", lambda r: os.remove(os.path.join(r, "adapters", "python", "claude-rules.md")), "claude-rules.md: thiếu file")
    case("min_profile sai", lambda r: edit(r, HL, "min_profile: regulated", "min_profile: strict"), "min_profile 'strict' không hợp lệ")
    case("pack README không có DP", lambda r: edit(r, "domain-packs/healthcare/README.md", "| DP-HLT-", "| XX-HLT-", -1), "chưa có control DP-")
    # baseline (P10)
    case("bỏ sensitive_path", lambda r: (edit(r, PY, '  - "Dockerfile"\n', ""), bump(r, PY)), "là nới lỏng kiểm soát", baseline=True)
    case("thêm sensitive_path (siết chặt)", lambda r: (edit(r, PY, '  - "Dockerfile"\n', '  - "Dockerfile"\n  - "**/secrets/**"\n'), bump(r, PY)), None, baseline=True)
    case("đổi nội dung không tăng version", lambda r: edit(r, PY, '  - "Dockerfile"\n', '  - "Dockerfile"\n  - "**/secrets/**"\n'), "version không tăng", baseline=True)
    case("hạ min_project_tier", lambda r: (edit(r, HL, "min_project_tier: T3", "min_project_tier: T2"), bump(r, HL)), "hạ min_project_tier T3 → T2", baseline=True)
    case("hạ min_data_class_assumed", lambda r: (edit(r, HL, "min_data_class_assumed: D3", "min_data_class_assumed: D2"), bump(r, HL)), "hạ min_data_class_assumed", baseline=True)
    case("xoá adapter", lambda r: shutil.rmtree(os.path.join(r, "adapters", "mobile")), "bị xoá so với baseline", baseline=True)
    case("nới lỏng có ADR hợp lệ", lambda r: (edit(r, HL, "min_project_tier: T3", "min_project_tier: T2"), bump(r, HL)), None, baseline=True, env="ADR-0006")
    case("nới lỏng với ADR không tồn tại", lambda r: (edit(r, HL, "min_project_tier: T3", "min_project_tier: T2"), bump(r, HL)), "không trỏ tới ADR", baseline=True, env="ADR-9999")

    print(f"contract: {'OK' if not failures else str(len(failures)) + ' lỗi'}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
