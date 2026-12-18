# Hoàn thiện pháp lý Khách sạn, Homestay (ANTT, PCCC, khai báo lưu trú)

> **Nhóm chuyên môn:** F&B, Nhà hàng, Khách sạn & Du lịch | **Kho độc lập:** `vbc-official/fnb-hotel-homestay-legal-setup` | **Giấy phép:** MIT

Hướng dẫn đầy đủ thủ tục pháp lý để đưa cơ sở lưu trú (Khách sạn, Homestay, Căn hộ dịch vụ, Villa) vào hoạt động hợp pháp tại Việt Nam: đăng ký kinh doanh, giấy phép An ninh trật tự (ANTT), thẩm duyệt/nghiệm thu PCCC, khai báo lưu trú và xếp hạng sao.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Hoàn thiện pháp lý Khách sạn, Homestay (ANTT, PCCC, khai báo lưu trú)** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Chuẩn bị khai trương khách sạn, homestay, nhà nghỉ, biệt thự du lịch hoặc căn hộ cho thuê ngắn ngày.
- Cơ sở lưu trú cũ cần rà soát bổ sung hồ sơ PCCC theo quy định mới hoặc chuyển đổi loại hình kinh doanh.
- Chủ đầu tư thuê lại tòa nhà để vận hành homestay/khách sạn cần kiểm tra điều kiện pháp lý của tòa nhà trước khi ký hợp đồng thuê.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `fnb-hotel-homestay-legal-setup` để thực hiện: Hoàn thiện pháp lý Khách sạn, Homestay (ANTT, PCCC, khai báo lưu trú)."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Hoàn thiện pháp lý Khách sạn, Homestay (ANTT, PCCC, khai báo lưu trú)."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Hoàn thiện pháp lý Khách sạn, Homestay (ANTT, PCCC, khai báo lưu trú)."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Du lịch số 09/2017/QH14 và Nghị định 168/2017/NĐ-CP quy định chi tiết một số điều của Luật Du lịch.
- Nghị định 96/2016/NĐ-CP (và Nghị định 56/2023/NĐ-CP sửa đổi) quy định điều kiện về an ninh, trật tự đối với một số ngành, nghề đầu tư kinh doanh có điều kiện.
- Nghị định 136/2020/NĐ-CP và Nghị định 50/2024/NĐ-CP quy định chi tiết một số điều và biện pháp thi hành Luật Phòng cháy và chữa cháy.
- Thông tư 144/2021/TT-BCA và quy định về thông báo lưu trú trực tuyến qua Cổng dịch vụ công Bộ Công an / ứng dụng VNeID.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Quy mô công trình lưu trú** | Số tầng, tổng khối tích (m3), số lượng phòng ngủ và loại hình (khách sạn, nhà nghỉ, homestay, villa). |
| **Hồ sơ pháp lý nhà đất** | Giấy chứng nhận quyền sử dụng đất/sở hữu nhà, hợp đồng thuê nhà công chứng (nếu thuê), giấy phép xây dựng. |
| **Thông tin chủ đầu tư/người đại diện** | Giấy phép kinh doanh (ngành nghề dịch vụ lưu trú ngắn ngày mã 5510), lý lịch tư pháp/CCCD của người đứng tên cơ sở. |
| **Dịch vụ đi kèm** | Có kinh doanh nhà hàng ăn uống, hồ bơi, spa hay bán đồ uống có cồn kèm theo hay không. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Quy mô công trình lưu trú": "<Số tầng, tổng khối tích (m3), số lượng phòng ngủ>",
  "Hồ sơ pháp lý nhà đất": "<Giấy chứng nhận quyền sử dụng đất/sở hữu nhà, hợ>",
  "Thông tin chủ đầu tư/người đại diện": "<Giấy phép kinh doanh (ngành nghề dịch vụ lưu trú>",
  "Dịch vụ đi kèm": "<Có kinh doanh nhà hàng ăn uống, hồ bơi, spa hay >"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Đăng ký ngành nghề kinh doanh và kiểm tra điều kiện quy hoạch
  - Thành lập Doanh nghiệp hoặc Hộ kinh doanh có mã ngành 5510 (Dịch vụ lưu trú ngắn ngày) tại địa điểm dự kiến kinh doanh.
  - Kiểm tra pháp lý căn hộ chung cư: lưu ý Luật Nhà ở cấm sử dụng căn hộ chung cư vào mục đích không phải để ở (trừ căn hộ dịch vụ/condotel được cấp phép mục đích thương mại dịch vụ).

### Bước 2: Hoàn thiện hồ sơ và điều kiện Phòng cháy chữa cháy (PCCC)
  - Phân loại quy mô công trình theo Nghị định 50/2024/NĐ-CP để xác định: cơ sở thuộc diện phải thẩm duyệt thiết kế & nghiệm thu PCCC hay cơ sở lập hồ sơ quản lý PCCC tại công an cấp huyện/xã.
  - Trang bị đầy đủ bình chữa cháy, đèn exit, sơ đồ thoát nạn, hệ thống báo cháy tự động, lối thoát nạn thứ 2 và tập huấn nghiệp vụ PCCC cho nhân viên.

### Bước 3: Xin Giấy chứng nhận đủ điều kiện về An ninh trật tự (ANTT)
  - Chuẩn bị hồ sơ theo Nghị định 96/2016/NĐ-CP & 56/2023/NĐ-CP gồm: Văn bản đề nghị, Giấy phép kinh doanh, Hồ sơ PCCC hợp lệ, Bản khai lý lịch và Phiếu lý lịch tư pháp của người chịu trách nhiệm về ANTT.
  - Nộp hồ sơ trực tuyến qua Cổng dịch vụ công Bộ Công an hoặc trực tiếp tại Phòng PC06 / Công an cấp huyện tùy quy mô.

### Bước 4: Thông báo đủ điều kiện cơ sở vật chất và đăng ký tài khoản khai báo lưu trú
  - Gửi văn bản thông báo thời điểm bắt đầu kinh doanh đến Sở Du lịch / Sở Văn hóa, Thể thao và Du lịch chậm nhất 15 ngày trước khi hoạt động.
  - Đăng ký tài khoản khai báo lưu trú trực tuyến (ASM / Cổng dịch vụ công) với Công an địa phương để thực hiện khai báo 100% khách Việt Nam và khách nước ngoài ngay khi check-in.

### Bước 5: Xin giấy phép phụ trợ và xếp hạng sao (nếu có nhu cầu)
  - Hoàn thiện thêm Giấy chứng nhận ATTP (nếu phục vụ ăn sáng/nhà hàng) và Giấy phép bán lẻ rượu/bia (nếu có quầy bar).
  - Đăng ký thẩm định xếp hạng 1-5 sao (mang tính tự nguyện theo Luật Du lịch 2017) nếu muốn sử dụng danh hiệu sao để quảng bá hợp pháp.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Thứ tự pháp lý bắt buộc: Giấy phép kinh doanh -> Hồ sơ/Nghiệm thu PCCC -> Giấy chứng nhận đủ điều kiện ANTT -> Thông báo hoạt động với Sở Du lịch.
- Nghĩa vụ khai báo lưu trú: Phải thực hiện ngay trong ngày hoặc trước 23h00 cùng ngày khách đến lưu trú (nếu khách đến sau 23h00 thì khai báo trước 08h00 sáng hôm sau).
- Quy định về hạng sao: Tuyệt đối không tự ý gắn '3 sao', '4 sao', '5 sao' trên biển hiệu hoặc OTA khi chưa có Quyết định công nhận hạng cơ sở lưu trú du lịch của cơ quan có thẩm quyền.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Ký hợp đồng thuê tòa nhà nguyên căn rồi sửa sang xong mới phát hiện tòa nhà không đạt chuẩn lối thoát nạn PCCC, không thể xin được giấy phép ANTT.
- [!] Quên khai báo lưu trú cho khách nước ngoài hoặc khai báo trễ hạn dẫn đến bị xử phạt hành chính nặng theo Nghị định 144/2021/NĐ-CP.
- [!] Cho thuê homestay trong chung cư để ở thông thường dẫn đến bị ban quản trị và chính quyền địa phương đình chỉ hoạt động.

### Checklist đầu ra bắt buộc
- [ ] Lộ trình và danh mục 6 loại giấy phép cần thiết theo đúng quy mô Khách sạn/Homestay.
- [ ] Bộ hồ sơ xin Giấy chứng nhận đủ điều kiện ANTT và hướng dẫn chuẩn bị hiện trường PCCC.
- [ ] Quy trình khai báo lưu trú trực tuyến cho lễ tân (khách nội địa và khách quốc tế).
- [ ] Checklist điều kiện tối thiểu về cơ sở vật chất kỹ thuật đối với cơ sở lưu trú theo Nghị định 168/2017/NĐ-CP.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/fnb-hotel-homestay-legal-setup.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\fnb-hotel-homestay-legal-setup` (Windows) hoặc `~/.gemini/config/plugins/fnb-hotel-homestay-legal-setup` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/fnb-hotel-homestay-legal-setup/` vào `.agents/skills/fnb-hotel-homestay-legal-setup` hoặc `.claude/skills/fnb-hotel-homestay-legal-setup`.

### Cấu trúc tệp trong Repository
```text
fnb-hotel-homestay-legal-setup/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/fnb-hotel-homestay-legal-setup/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
