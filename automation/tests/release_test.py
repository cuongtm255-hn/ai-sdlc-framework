"""Self-test cho automation/release.py trên một repo git tạm.

Chạy: python automation/tests/release_test.py   (run-tests.sh gọi script này)
"""
import contextlib
import hashlib
import importlib.util
import io
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
spec = importlib.util.spec_from_file_location("release", os.path.join(ROOT, "automation", "release.py"))
rel = importlib.util.module_from_spec(spec)
spec.loader.exec_module(rel)
failures = []


def git(repo, *args):
    subprocess.run(["git", "-C", repo, "-c", "user.name=t", "-c", "user.email=t@example.com", *args],
                   check=True, capture_output=True)


def write(repo, path, text):
    p = os.path.join(repo, *path.split("/"))
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def commit_version(repo, ver, changelog=True):
    write(repo, "VERSION", ver + "\n")
    write(repo, "adoption/project-profile.template.yaml", f'framework:\n  version: "{ver}"\n')
    write(repo, "CHANGELOG.md", "# Changelog\n\n" + (f"## [{ver}] - 2026-12-05\n### Added\n- Xem [ADR](docs/adr/x.md).\n\n" if changelog else "")
          + "## [0.0.1] - 2026-01-01\n- cũ\n")
    write(repo, "automation/install-conftest.sh", 'VERSION="0.71.1"\nSHA256="' + "a" * 64 + '"\n')
    write(repo, ".github/workflows/v.yml", "steps:\n  - uses: actions/checkout@" + "b" * 40 + " # v4.3.1\n")
    git(repo, "add", "-A")
    git(repo, "commit", "-q", "-m", f"release {ver}")


def run(argv):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = rel.main(argv)
    return rc, buf.getvalue()


def expect(name, cond, detail=""):
    if not cond:
        failures.append(name)
        print(f"  ✗ {name}\n{detail}")


def main():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except (AttributeError, ValueError):
            pass
    print("== release.py ==")
    with tempfile.TemporaryDirectory() as d:
        repo, out = os.path.join(d, "repo"), os.path.join(d, "dist")
        os.makedirs(repo)
        git(repo, "init", "-q")
        commit_version(repo, "1.2.3")
        git(repo, "tag", "-a", "v1.2.3", "-m", "v1.2.3")
        rc, o = run(["v1.2.3", "--repo", repo, "--out", out, "--link-base", "https://example.com/blob/v1.2.3/",
                     "--attested-repo", "example-org/example-repo"])
        expect("tag hợp lệ phải phát hành được", rc == 0, o)
        names = sorted(os.listdir(out)) if os.path.isdir(out) else []
        expect("đủ artifact", names == sorted(["ai-sdlc-framework-1.2.3.tar.gz", "ai-sdlc-framework-1.2.3.zip",
                                               "ai-sdlc-framework-1.2.3.cdx.json", "RELEASE_NOTES.md", "SHA256SUMS"]), str(names))
        if "SHA256SUMS" in names:
            ok = True
            for line in open(os.path.join(out, "SHA256SUMS"), encoding="utf-8").read().split("\n"):
                if line:
                    h, n = line.split("  ")
                    ok &= hashlib.sha256(open(os.path.join(out, n), "rb").read()).hexdigest() == h
            expect("SHA256SUMS khớp", ok)
            bom = json.load(open(os.path.join(out, "ai-sdlc-framework-1.2.3.cdx.json"), encoding="utf-8"))
            comp = {c["name"]: c for c in bom["components"]}
            expect("SBOM có conftest + action ghim", bom["specVersion"] == "1.5" and "conftest" in comp
                   and "actions/checkout" in comp and comp["conftest"]["hashes"][0]["content"] == "a" * 64, json.dumps(comp)[:300])
            notes = open(os.path.join(out, "RELEASE_NOTES.md"), encoding="utf-8").read()
            expect("release notes chỉ có mục của version, link tuyệt đối", "## [1.2.3]" in notes and "0.0.1" not in notes
                   and "](https://example.com/blob/v1.2.3/docs/adr/x.md)" in notes, notes)
            expect("release notes có lệnh xác minh attestation",
                   "gh attestation verify ai-sdlc-framework-1.2.3.tar.gz -R example-org/example-repo" in notes, notes)
        git(repo, "tag", "v1.2.4")  # lightweight
        rc, o = run(["v1.2.4", "--repo", repo, "--out", out])
        expect("tag không annotated phải bị từ chối", rc == 1 and "annotated" in o, o)
        git(repo, "tag", "-a", "v9.9.9", "-m", "x")
        rc, o = run(["v9.9.9", "--repo", repo, "--out", out])
        expect("VERSION khác tag phải bị từ chối", rc == 1 and "VERSION tại v9.9.9" in o, o)
        commit_version(repo, "1.3.0", changelog=False)
        git(repo, "tag", "-a", "v1.3.0", "-m", "x")
        rc, o = run(["v1.3.0", "--repo", repo, "--out", out])
        expect("thiếu mục CHANGELOG phải bị từ chối", rc == 1 and "không có mục [1.3.0]" in o, o)
        rc, o = run(["1.3.0", "--repo", repo, "--out", out])
        expect("tên tag sai định dạng phải bị từ chối", rc == 1, o)
    print(f"release: {'OK' if not failures else str(len(failures)) + ' lỗi'}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
