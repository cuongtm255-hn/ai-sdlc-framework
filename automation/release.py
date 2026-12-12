"""Đóng gói một bản phát hành của framework từ git tag (không từ working tree).

Chạy: python automation/release.py <tag, vd. v0.11.0> [--out dist] [--repo .]

Sinh trong <out>/:
  ai-sdlc-framework-<ver>.tar.gz, ai-sdlc-framework-<ver>.zip   (git archive của tag, prefix ai-sdlc-framework-<ver>/)
  ai-sdlc-framework-<ver>.cdx.json                               (SBOM CycloneDX 1.5 — phụ thuộc vận hành được ghim)
  RELEASE_NOTES.md                                               (mục của version trong CHANGELOG.md tại tag; --link-base đổi link tương đối)
  SHA256SUMS                                                     (checksum mọi file trên)
Kiểm tra: tag tồn tại, là annotated tag, VERSION tại tag = tên tag bỏ "v",
          adoption/project-profile.template.yaml tại tag có cùng framework.version, CHANGELOG có mục version.
Chỉ dùng thư viện chuẩn + git. Exit: 0 đạt · 1 lỗi.
Bản phát hành chỉ có checksum + SBOM; ký số (Sigstore/GPG) là việc của người phát hành — ADR-0007.
"""
import argparse
import hashlib
import json
import os
import re
import subprocess
import sys
import uuid
from datetime import datetime, timezone


def git(repo, *args, binary=False):
    r = subprocess.run(["git", "-C", repo, *args], capture_output=True)
    if r.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)}: {r.stderr.decode('utf-8', 'replace').strip()}")
    return r.stdout if binary else r.stdout.decode("utf-8")


def show(repo, tag, path):
    return git(repo, "show", f"{tag}:{path}").replace("\r\n", "\n")


def changelog_section(text, ver):
    m = re.search(rf"^## \[{re.escape(ver)}\][^\n]*\n(.*?)(?=^## \[|\Z)", text, re.M | re.S)
    return m.group(0).strip() + "\n" if m else None


def sbom(repo, tag, ver, commit, created):
    """Phụ thuộc vận hành được ghim trong bản phát hành (framework không có thư viện runtime)."""
    comps = []
    try:
        inst = show(repo, tag, "automation/install-conftest.sh")
        v = re.search(r'^VERSION="([^"]+)"', inst, re.M)
        h = re.search(r'^SHA256="([0-9a-f]{64})"', inst, re.M)
        if v:
            c = {"type": "application", "name": "conftest", "version": v.group(1),
                 "purl": f"pkg:github/open-policy-agent/conftest@v{v.group(1)}",
                 "description": "Policy engine cho POL-007 (ADR-0004), tải bởi automation/install-conftest.sh"}
            if h:
                c["hashes"] = [{"alg": "SHA-256", "content": h.group(1)}]
            comps.append(c)
    except RuntimeError:
        pass
    seen = set()
    for wf in git(repo, "ls-tree", "-r", "--name-only", tag).splitlines():
        if not re.search(r"(^\.github/workflows/|workflows/).*\.ya?ml$", wf):
            continue
        for m in re.finditer(r"uses:\s*([\w.-]+/[\w.-]+)@([0-9a-f]{40})(?:\s*#\s*(\S+))?", show(repo, tag, wf)):
            key = (m.group(1), m.group(2))
            if key in seen:
                continue
            seen.add(key)
            comps.append({"type": "application", "name": m.group(1), "version": m.group(3) or m.group(2),
                          "purl": f"pkg:github/{m.group(1)}@{m.group(2)}",
                          "description": f"GitHub Action ghim theo commit SHA (dùng trong {wf})"})
    return {
        "bomFormat": "CycloneDX", "specVersion": "1.5", "serialNumber": f"urn:uuid:{uuid.uuid4()}", "version": 1,
        "metadata": {"timestamp": created,
                     "component": {"type": "framework", "name": "ai-sdlc-framework", "version": ver,
                                   "properties": [{"name": "git:commit", "value": commit}, {"name": "git:tag", "value": tag}]},
                     "properties": [{"name": "note", "value": "Không có thư viện runtime; script chỉ dùng thư viện chuẩn Python/bash. "
                                                              "Liệt kê công cụ/Action được ghim mà framework tải hoặc gọi."}]},
        "components": comps,
    }


def main(argv=None):
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    here = os.path.dirname(os.path.abspath(__file__))
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("tag")
    ap.add_argument("--out", default="dist")
    ap.add_argument("--repo", default=os.path.dirname(here))
    ap.add_argument("--attested-repo", help="owner/repo có GitHub artifact attestation cho bản này (release.yml) — thêm lệnh xác minh vào release notes")
    ap.add_argument("--link-base", help="URL gốc để đổi link tương đối trong release notes, vd. https://github.com/<org>/<repo>/blob/<tag>/")
    a = ap.parse_args(argv)
    repo, tag = a.repo, a.tag
    errors = []
    if not re.match(r"^v\d+\.\d+\.\d+$", tag):
        print(f"✗ tag '{tag}' phải có dạng vX.Y.Z")
        return 1
    ver = tag[1:]
    try:
        if git(repo, "cat-file", "-t", tag).strip() != "tag":
            errors.append(f"{tag} không phải annotated tag (dùng git tag -a)")
        commit = git(repo, "rev-list", "-n", "1", tag).strip()
        vfile = show(repo, tag, "VERSION").strip()
        if vfile != ver:
            errors.append(f"VERSION tại {tag} là '{vfile}', khác '{ver}'")
        prof = show(repo, tag, "adoption/project-profile.template.yaml")
        m = re.search(r'^\s+version:\s*"([^"]+)"', prof, re.M)
        if not m or m.group(1) != ver:
            errors.append(f"framework.version trong project-profile.template.yaml tại {tag} không phải '{ver}'")
        notes = changelog_section(show(repo, tag, "CHANGELOG.md"), ver)
        if not notes:
            errors.append(f"CHANGELOG.md tại {tag} không có mục [{ver}]")
    except RuntimeError as e:
        print(f"✗ {e}")
        return 1
    if errors:
        for e in errors:
            print(f"✗ {e}")
        return 1

    os.makedirs(a.out, exist_ok=True)
    base = f"ai-sdlc-framework-{ver}"
    files = []
    for fmt, ext in (("tar.gz", "tar.gz"), ("zip", "zip")):
        p = os.path.join(a.out, f"{base}.{ext}")
        with open(p, "wb") as f:
            f.write(git(repo, "archive", f"--format={fmt}", f"--prefix={base}/", tag, binary=True))
        files.append(p)
    created = git(repo, "log", "-1", "--format=%cI", tag).strip() or datetime.now(timezone.utc).isoformat()
    p = os.path.join(a.out, f"{base}.cdx.json")
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        json.dump(sbom(repo, tag, ver, commit, created), f, ensure_ascii=False, indent=2)
        f.write("\n")
    files.append(p)
    if a.link_base:
        base_url = a.link_base.rstrip("/") + "/"
        notes = re.sub(r"\]\((?!https?://|#|mailto:)([^)\s]+)\)", lambda m: f"]({base_url}{m.group(1)})", notes)
    p = os.path.join(a.out, "RELEASE_NOTES.md")
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(notes + f"\n---\nCommit `{commit}`. Kiểm tra toàn vẹn: `sha256sum -c SHA256SUMS`.\n")
        if a.attested_repo:
            f.write(f"Xác minh nguồn gốc (provenance ký bằng Sigstore, build từ đúng tag trong GitHub Actions): "
                    f"`gh attestation verify {base}.tar.gz -R {a.attested_repo}`.\n")
    files.append(p)
    lines = []
    for p in files:
        with open(p, "rb") as f:
            lines.append(f"{hashlib.sha256(f.read()).hexdigest()}  {os.path.basename(p)}")
    with open(os.path.join(a.out, "SHA256SUMS"), "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")
    print(f"✔ {tag} ({commit[:7]}) → {a.out}/")
    for line in lines:
        print(f"  {line}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
