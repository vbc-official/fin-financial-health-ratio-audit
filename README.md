# Chẩn đoán sức khỏe tài chính doanh nghiệp qua 16 chỉ số cốt lõi

> **Nhóm chuyên môn:** Tài chính Doanh nghiệp, Dòng tiền & Gọi vốn | **Kho độc lập:** `vbc-official/fin-financial-health-ratio-audit` | **Giấy phép:** MIT

Thực hiện kiểm tra sức khỏe tài chính toàn diện (Financial Health Audit) thông qua 16 chỉ số cốt lõi thuộc 4 nhóm: Thanh khoản, Đòn bẩy & Trả nợ, Hiệu quả hoạt động và Khả năng sinh lời (bao gồm phân tích DuPont & Altman Z-Score).

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Chẩn đoán sức khỏe tài chính doanh nghiệp qua 16 chỉ số cốt lõi** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Ban giám đốc hoặc nhà đầu tư cần bức tranh chẩn đoán nhanh nhưng đầy đủ về sức khỏe tài chính doanh nghiệp qua 2-3 năm gần nhất.
- Doanh nghiệp chuẩn bị đánh giá tín nhiệm nội bộ, trước khi vay vốn lớn hoặc trước khi M&A.
- Cần phát hiện sớm các dấu hiệu suy yếu ngầm (lợi nhuận tăng nhưng dòng tiền kinh doanh âm, đòn bẩy quá cao, vòng quay tồn kho chậm lại).

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `fin-financial-health-ratio-audit` để thực hiện: Chẩn đoán sức khỏe tài chính doanh nghiệp qua 16 chỉ số cốt lõi."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Chẩn đoán sức khỏe tài chính doanh nghiệp qua 16 chỉ số cốt lõi."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Chẩn đoán sức khỏe tài chính doanh nghiệp qua 16 chỉ số cốt lõi."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Chuẩn mực phân tích Báo cáo tài chính doanh nghiệp (CFA Institute Financial Statement Analysis).
- Dữ liệu đầu vào từ Báo cáo tài chính chuẩn Thông tư 200/2014/TT-BTC hoặc VAS/IFRS.
- Mô hình phân tích tách lớp DuPont (ROE = Biên lợi nhuận ròng x Vòng quay tài sản x Đòn bẩy tài chính) và mô hình dự báo rủi ro phá sản Altman Z-Score.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **BCTC 2-3 năm gần nhất** | Bảng Cân đối kế toán, Báo cáo Kết quả kinh doanh và Báo cáo Lưu chuyển tiền tệ. |
| **Thông tin ngành nghề** | Ngành hoạt động chính (Sản xuất, Thương mại, Dịch vụ, Xây lắp, Công nghệ) để đối chiếu chuẩn ngành (Benchmark). |
| **Chi tiết nợ vay & Lãi vay** | Phân tách nợ vay ngắn hạn, dài hạn, chi phí lãi vay và lịch trả nợ gốc trong năm tới. |
| **Thuyết minh công nợ & Tồn kho** | Chi tiết tuổi nợ phải thu, hàng tồn kho chậm luân chuyển và các giao dịch với bên liên kết. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "BCTC 2-3 năm gần nhất": "<Bảng Cân đối kế toán, Báo cáo Kết quả kinh doanh>",
  "Thông tin ngành nghề": "<Ngành hoạt động chính (Sản xuất, Thương mại, Dịc>",
  "Chi tiết nợ vay & Lãi vay": "<Phân tách nợ vay ngắn hạn, dài hạn, chi phí lãi >",
  "Thuyết minh công nợ & Tồn kho": "<Chi tiết tuổi nợ phải thu, hàng tồn kho chậm luâ>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Kiểm tra tính sạch và chất lượng dữ liệu BCTC đầu vào
  - Kiểm tra nhanh các dấu hiệu bất thường: dòng tiền từ hoạt động kinh doanh (CFO) âm nhiều năm liên tiếp trong khi lợi nhuận ròng dương, tồn kho/phải thu tăng đột biến.
  - Tính giá trị bình quân đầu kỳ - cuối kỳ cho các khoản mục trên Bảng cân đối kế toán khi ghép với chỉ tiêu lưu lượng trên P&L.

### Bước 2: Tính toán Nhóm 1 (Thanh khoản) và Nhóm 2 (Đòn bẩy & Trả nợ)
  - Nhóm Thanh khoản (4 chỉ số): Hệ số thanh toán hiện hành (Current Ratio), Thanh toán nhanh (Quick Ratio), Thanh toán tức thời (Cash Ratio), Vốn lưu động ròng (NWC).
  - Nhóm Đòn bẩy (4 chỉ số): Nợ phải trả/Vốn CSH (D/E), Tổng Nợ vay/EBITDA, Hệ số khả năng trả lãi (ICR = EBIT/Lãi vay), Hệ số khả năng trả nợ (DSCR).

### Bước 3: Tính toán Nhóm 3 (Hiệu quả hoạt động) và Nhóm 4 (Sinh lời)
  - Nhóm Hoạt động (4 chỉ số): Số ngày thu tiền (DSO), Số ngày tồn kho (DIO), Số ngày trả tiền (DPO), Vòng quay tổng tài sản (Asset Turnover).
  - Nhóm Sinh lời (4 chỉ số): Biên lợi nhuận gộp (Gross Margin), Biên EBITDA, Tỷ suất sinh lời trên tài sản (ROA), Tỷ suất sinh lời trên vốn chủ sở hữu (ROE).

### Bước 4: Chạy phân tích DuPont 3 nhân tố và Altman Z-Score
  - Phân tách ROE theo mô hình DuPont để biết doanh nghiệp tạo ra ROE cao nhờ Biên lợi nhuận tốt, Vòng quay vốn nhanh hay do Vay nợ quá nhiều.
  - Tính chỉ số Altman Z-Score (phiên bản cho doanh nghiệp tư nhân/chưa niêm yết) để phân vùng An toàn, Cảnh báo xám hay Nguy cơ kiệt quệ tài chính.

### Bước 5: Xếp hạng cảnh báo (Đèn giao thông) và Đề xuất phác đồ cải thiện
  - Gắn cờ Xanh / Vàng / Đỏ cho từng trong 16 chỉ số dựa trên ngưỡng an toàn tài chính và chuẩn ngành.
  - Đề xuất 3-5 hành động ưu tiên tác động mạnh nhất để đưa các chỉ số Đỏ về vùng an toàn trong 2 quý tới.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Current Ratio = Tài sản ngắn hạn / Nợ ngắn hạn (ngưỡng an toàn thường >= 1.2 - 1.5); Quick Ratio = (Tiền + Đầu tư NH + Phải thu) / Nợ ngắn hạn (ngưỡng >= 1.0).
- Interest Coverage Ratio (ICR) = EBIT / Chi phí lãi vay (ngưỡng an toàn >= 2.5x - 3.0x).
- DuPont ROE = (Lợi nhuận ròng / Doanh thu) x (Doanh thu / Tài sản BQ) x (Tài sản BQ / Vốn CSH BQ).
- Chất lượng lợi nhuận (Cash Conversion) = Dòng tiền hoạt động (CFO) / Lợi nhuận ròng (lý tưởng >= 0.8 - 1.0).

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Đọc từng chỉ số đơn lẻ mà không đặt trong bối cảnh ngành (ví dụ: siêu thị bán lẻ thường có Current Ratio < 1.0 nhưng vẫn rất khỏe vì CCC âm).
- [!] Nhìn ROE cao ngất ngưởng mà không nhận ra nó được đẩy lên nhờ đòn bẩy nợ vay nguy hiểm (D/E > 3-4x) chứ không phải hiệu quả kinh doanh.
- [!] Bỏ qua Báo cáo Lưu chuyển tiền tệ (CFO) khi chẩn đoán, dẫn đến không phát hiện được 'lãi giả, lỗ thật' do đọng vốn ở tồn kho và phải thu.

### Checklist đầu ra bắt buộc
- [ ] Bảng chẩn đoán 16 chỉ số tài chính cốt lõi qua 3 năm (kèm trạng thái Xanh/Vàng/Đỏ).
- [ ] Bảng phân tách DuPont ROE và Điểm số rủi ro Altman Z-Score.
- [ ] Báo cáo nhận diện Top 5 rủi ro tài chính tiềm ẩn (Red Flags) và Chất lượng dòng tiền.
- [ ] Kế hoạch hành động cải thiện các chỉ số yếu kém trong 90-180 ngày.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/fin-financial-health-ratio-audit.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\fin-financial-health-ratio-audit` (Windows) hoặc `~/.gemini/config/plugins/fin-financial-health-ratio-audit` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/fin-financial-health-ratio-audit/` vào `.agents/skills/fin-financial-health-ratio-audit` hoặc `.claude/skills/fin-financial-health-ratio-audit`.

### Cấu trúc tệp trong Repository
```text
fin-financial-health-ratio-audit/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/fin-financial-health-ratio-audit/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
