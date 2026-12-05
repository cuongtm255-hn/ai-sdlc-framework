# Adapter: Mobile (Android, iOS, Flutter, React Native)

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.4.0

Cấu hình máy đọc: [adapter.yaml](adapter.yaml) · Quy tắc cho agent: [claude-rules.md](claude-rules.md)

Đặc thù mobile so với web: ứng dụng chạy trên thiết bị người dùng (có thể bị dịch ngược), phát hành qua kho ứng dụng (khó rollback ngay), và giữ **khoá ký ứng dụng** — mất khoá ký là sự cố nghiêm trọng.

## CI gợi ý
1. Build debug + unit test cho từng nền tảng
2. Lint (Android Lint/detekt, SwiftLint, `flutter analyze`, ESLint)
3. Semgrep + MobSF trên bản build (SAST) — T2+
4. SCA cho Gradle, CocoaPods/SPM, pub, npm
5. gitleaks; SBOM (G5)
6. Ký bản release **chỉ trong pipeline** với khoá lấy từ secret store của CI — không bao giờ trong repo hay trên máy có agent

## Release & rollback (bổ sung G5)
- Phát hành theo giai đoạn (staged rollout / phased release) và feature flag phía server cho tính năng rủi ro.
- Có cơ chế buộc cập nhật (minimum supported version) cho lỗi bảo mật.
- Rollback = phát hành bản sửa + tắt feature flag; ghi rõ trong release record vì không thể thu hồi bản đã cài.

## Definition of Done cho stack
- [ ] Không bật `debuggable`, `allowBackup`, cleartext traffic hay `NSAllowsArbitraryLoads` trong bản release
- [ ] Dữ liệu nhạy cảm lưu bằng Keystore/Keychain (hoặc thư viện secure storage tương ứng), không trong SharedPreferences/UserDefaults/AsyncStorage
- [ ] Không có API key bí mật trong mã ứng dụng (mọi thứ trong app đều đọc được sau khi dịch ngược)
- [ ] Quyền (permissions) mới có lý do và được PO duyệt (ảnh hưởng privacy và review của kho ứng dụng)
- [ ] Log không chứa PII/token trong bản release
