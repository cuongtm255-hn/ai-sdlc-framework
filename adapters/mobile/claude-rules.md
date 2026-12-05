# Quy tắc agent — Mobile
<!-- Chép vào mục 4–6 của CLAUDE.md dự án, điền lệnh thực tế. -->

- **Không bao giờ** đọc, tạo, di chuyển hay in khoá ký (`*.jks`, `*.keystore`, `*.p12`, `*.mobileprovision`), mật khẩu keystore hay cấu hình ký; hook `guard.sh` chặn các file này.
- Không đặt secret (API key bí mật, client secret) trong mã ứng dụng hay file cấu hình đóng gói vào app; secret thuộc về backend.
- Thay đổi `AndroidManifest.xml`, `Info.plist`, entitlements, network security config, quyền (permissions), deep link, cấu hình ký/minify → **T3**: dừng, nêu tác động bảo mật/privacy, cần Security review.
- Xác thực, lưu token, sinh trắc học, thanh toán in-app → **T3**.
- Dùng Keystore/Keychain hoặc secure storage cho dữ liệu nhạy cảm; không lưu token trong SharedPreferences/UserDefaults/AsyncStorage.
- WebView: không bật JavaScript bridge cho nội dung không tin cậy; không tắt kiểm tra chứng chỉ TLS.
- Không tự nâng `minSdk`/`targetSdk`/iOS deployment target hay phiên bản Flutter/React Native: thay đổi này là **T3** cần ADR.
- Dùng đúng công cụ của repo (Gradle/Xcode/SPM/CocoaPods/pub/npm); không thêm công cụ build thứ hai.
