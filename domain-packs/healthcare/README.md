# Domain Pack: Y tế (Healthcare)

**Owner:** AI Governance Board · **Trạng thái:** Draft · **Version:** 0.4.0

Sàn: profile `regulated`, project Tier ≥ T3, giả định dữ liệu sức khoẻ là **D3** ([pack.yaml](pack.yaml)). Áp dụng cho hệ thống thông tin bệnh viện (HIS/EMR/LIS/PACS), hồ sơ bệnh án điện tử, telehealth, ứng dụng sức khoẻ, và phần mềm có chức năng hỗ trợ chẩn đoán/điều trị. Ưu tiên: **an toàn người bệnh và bảo mật dữ liệu sức khoẻ**.

## Control bổ sung

| ID | Control | Gate |
|---|---|---|
| DP-HLT-001 | Xác định phần mềm có phải **thiết bị y tế / phần mềm là thiết bị y tế (SaMD)** theo quy định áp dụng không; nếu có, áp dụng quy trình vòng đời và quản lý rủi ro thiết bị y tế bên cạnh framework | G0 |
| DP-HLT-002 | Dữ liệu sức khoẻ (hồ sơ bệnh án, kết quả xét nghiệm, hình ảnh) là **D3**: không đưa vào AI kênh public; dữ liệu dùng cho phát triển/test phải tổng hợp hoặc khử định danh đã được DPO xác nhận | G0, G3 |
| DP-HLT-003 | Chức năng ảnh hưởng tới chẩn đoán, chỉ định, liều thuốc, cảnh báo lâm sàng là **T4**: AI chỉ A1 trong phát triển; kết quả do người có chuyên môn y tế kiểm chứng bằng bộ ca đã biết đáp án | G2, G3, G4 |
| DP-HLT-004 | Tính năng AI trong sản phẩm (hỗ trợ quyết định lâm sàng, chatbot sức khoẻ): là **công cụ hỗ trợ**, không thay thế nhân viên y tế; hiển thị mức tin cậy và giới hạn; nhân viên y tế có thể bỏ qua/ghi đè; eval độ chính xác và thiên lệch theo nhóm bệnh nhân | G2, G4, G6 |
| DP-HLT-005 | Ghi nhật ký truy cập hồ sơ bệnh án (ai, khi nào, xem gì) không sửa được; review định kỳ | G2, G6 |
| DP-HLT-006 | Tích hợp chuẩn trao đổi dữ liệu y tế (HL7 v2, FHIR, DICOM): contract test; thay đổi mapping mã (ICD, mã thuốc, đơn vị đo) là **T3** | G2, G4 |
| DP-HLT-007 | Giám sát sau triển khai: sự cố liên quan an toàn người bệnh báo ngay theo quy trình của cơ sở y tế, không chỉ theo SLA phần mềm | G6 |

## Rủi ro bổ sung (thêm vào risk register)
- Sai đơn vị/mã/liều do code AI sinh gây hại cho người bệnh
- Rò rỉ dữ liệu sức khoẻ qua prompt, log hoặc dịch vụ AI bên thứ ba
- Mô hình AI kém chính xác với nhóm bệnh nhân ít dữ liệu (thiên lệch)
- Nhân viên y tế tin tưởng quá mức vào gợi ý của AI (automation bias)

## Văn bản & chuẩn tham chiếu (`TODO(verify)` với Legal/bộ phận quản lý chất lượng)
- Việt Nam: Luật Khám bệnh, chữa bệnh 2023; quy định về hồ sơ bệnh án điện tử (vd. Thông tư 46/2018/TT-BYT và văn bản thay thế); quy định về quản lý trang thiết bị y tế; Luật Bảo vệ dữ liệu cá nhân số 91/2025/QH15 và Nghị định 356/2025/NĐ-CP (thay Nghị định 13/2023/NĐ-CP từ 01/01/2026) — xem [ma trận điều khoản](../../governance/compliance/vn-bvdlcn-2025.md)
- Quốc tế (khi sản phẩm hướng tới thị trường tương ứng): IEC 62304 (vòng đời phần mềm thiết bị y tế), ISO 14971 (quản lý rủi ro thiết bị y tế), HIPAA (Hoa Kỳ), EU MDR và EU AI Act cho thiết bị y tế có AI
