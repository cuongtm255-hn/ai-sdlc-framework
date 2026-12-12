# 05 — Release (Gate G5)

**Owner:** Release Manager · **Trạng thái:** Draft · **Version:** 0.11.0

**Mục tiêu:** phát hành có kiểm soát, có thể hoàn tác, có bằng chứng.

| | |
|---|---|
| **Đầu vào** | G4 đạt, release candidate |
| **Hoạt động** | Change request/CAB (T3+); release notes (kèm disclosure AI); SBOM; kiểm tra rollback; phê duyệt; triển khai theo pipeline (con người kích hoạt) |
| **Vai trò của AI** | A1–A2: soạn release notes, kiểm tra checklist. **Không tự triển khai production** |
| **Đầu ra** | Release record, SBOM, release notes, approval |
| **Gate** | [G5](../../quality-gates/README.md#g5--release) — Release Manager (+ CAB) |
| **Templates** | [release-record](../../templates/release-record.template.md), [gate-record](../../templates/gate-record.template.md), [security-policy](../../templates/security-policy.template.md) |
| **Evidence** | CTL-010 |
