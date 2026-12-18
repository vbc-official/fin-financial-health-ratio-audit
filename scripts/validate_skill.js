#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
  "id": "246",
  "slug": "fin-financial-health-ratio-audit",
  "title": "Chẩn đoán sức khỏe tài chính doanh nghiệp qua 16 chỉ số cốt lõi",
  "description": "Thực hiện kiểm tra sức khỏe tài chính toàn diện (Financial Health Audit) thông qua 16 chỉ số cốt lõi thuộc 4 nhóm: Thanh khoản, Đòn bẩy & Trả nợ, Hiệu quả hoạt động và Khả năng sinh lời (bao gồm phân tích DuPont & Altman Z-Score).",
  "category": "Tài chính Doanh nghiệp, Dòng tiền & Gọi vốn",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "BCTC 2-3 năm gần nhất",
      "detail": "Bảng Cân đối kế toán, Báo cáo Kết quả kinh doanh và Báo cáo Lưu chuyển tiền tệ."
    },
    {
      "field": "Thông tin ngành nghề",
      "detail": "Ngành hoạt động chính (Sản xuất, Thương mại, Dịch vụ, Xây lắp, Công nghệ) để đối chiếu chuẩn ngành (Benchmark)."
    },
    {
      "field": "Chi tiết nợ vay & Lãi vay",
      "detail": "Phân tách nợ vay ngắn hạn, dài hạn, chi phí lãi vay và lịch trả nợ gốc trong năm tới."
    },
    {
      "field": "Thuyết minh công nợ & Tồn kho",
      "detail": "Chi tiết tuổi nợ phải thu, hàng tồn kho chậm luân chuyển và các giao dịch với bên liên kết."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra tính sạch và chất lượng dữ liệu BCTC đầu vào",
      "actions": [
        "Kiểm tra nhanh các dấu hiệu bất thường: dòng tiền từ hoạt động kinh doanh (CFO) âm nhiều năm liên tiếp trong khi lợi nhuận ròng dương, tồn kho/phải thu tăng đột biến.",
        "Tính giá trị bình quân đầu kỳ - cuối kỳ cho các khoản mục trên Bảng cân đối kế toán khi ghép với chỉ tiêu lưu lượng trên P&L."
      ]
    },
    {
      "stepTitle": "Tính toán Nhóm 1 (Thanh khoản) và Nhóm 2 (Đòn bẩy & Trả nợ)",
      "actions": [
        "Nhóm Thanh khoản (4 chỉ số): Hệ số thanh toán hiện hành (Current Ratio), Thanh toán nhanh (Quick Ratio), Thanh toán tức thời (Cash Ratio), Vốn lưu động ròng (NWC).",
        "Nhóm Đòn bẩy (4 chỉ số): Nợ phải trả/Vốn CSH (D/E), Tổng Nợ vay/EBITDA, Hệ số khả năng trả lãi (ICR = EBIT/Lãi vay), Hệ số khả năng trả nợ (DSCR)."
      ]
    },
    {
      "stepTitle": "Tính toán Nhóm 3 (Hiệu quả hoạt động) và Nhóm 4 (Sinh lời)",
      "actions": [
        "Nhóm Hoạt động (4 chỉ số): Số ngày thu tiền (DSO), Số ngày tồn kho (DIO), Số ngày trả tiền (DPO), Vòng quay tổng tài sản (Asset Turnover).",
        "Nhóm Sinh lời (4 chỉ số): Biên lợi nhuận gộp (Gross Margin), Biên EBITDA, Tỷ suất sinh lời trên tài sản (ROA), Tỷ suất sinh lời trên vốn chủ sở hữu (ROE)."
      ]
    },
    {
      "stepTitle": "Chạy phân tích DuPont 3 nhân tố và Altman Z-Score",
      "actions": [
        "Phân tách ROE theo mô hình DuPont để biết doanh nghiệp tạo ra ROE cao nhờ Biên lợi nhuận tốt, Vòng quay vốn nhanh hay do Vay nợ quá nhiều.",
        "Tính chỉ số Altman Z-Score (phiên bản cho doanh nghiệp tư nhân/chưa niêm yết) để phân vùng An toàn, Cảnh báo xám hay Nguy cơ kiệt quệ tài chính."
      ]
    },
    {
      "stepTitle": "Xếp hạng cảnh báo (Đèn giao thông) và Đề xuất phác đồ cải thiện",
      "actions": [
        "Gắn cờ Xanh / Vàng / Đỏ cho từng trong 16 chỉ số dựa trên ngưỡng an toàn tài chính và chuẩn ngành.",
        "Đề xuất 3-5 hành động ưu tiên tác động mạnh nhất để đưa các chỉ số Đỏ về vùng an toàn trong 2 quý tới."
      ]
    }
  ],
  "rules": [
    "Current Ratio = Tài sản ngắn hạn / Nợ ngắn hạn (ngưỡng an toàn thường >= 1.2 - 1.5); Quick Ratio = (Tiền + Đầu tư NH + Phải thu) / Nợ ngắn hạn (ngưỡng >= 1.0).",
    "Interest Coverage Ratio (ICR) = EBIT / Chi phí lãi vay (ngưỡng an toàn >= 2.5x - 3.0x).",
    "DuPont ROE = (Lợi nhuận ròng / Doanh thu) x (Doanh thu / Tài sản BQ) x (Tài sản BQ / Vốn CSH BQ).",
    "Chất lượng lợi nhuận (Cash Conversion) = Dòng tiền hoạt động (CFO) / Lợi nhuận ròng (lý tưởng >= 0.8 - 1.0)."
  ],
  "pitfalls": [
    "Đọc từng chỉ số đơn lẻ mà không đặt trong bối cảnh ngành (ví dụ: siêu thị bán lẻ thường có Current Ratio < 1.0 nhưng vẫn rất khỏe vì CCC âm).",
    "Nhìn ROE cao ngất ngưởng mà không nhận ra nó được đẩy lên nhờ đòn bẩy nợ vay nguy hiểm (D/E > 3-4x) chứ không phải hiệu quả kinh doanh.",
    "Bỏ qua Báo cáo Lưu chuyển tiền tệ (CFO) khi chẩn đoán, dẫn đến không phát hiện được 'lãi giả, lỗ thật' do đọng vốn ở tồn kho và phải thu."
  ],
  "checklist": [
    "Bảng chẩn đoán 16 chỉ số tài chính cốt lõi qua 3 năm (kèm trạng thái Xanh/Vàng/Đỏ).",
    "Bảng phân tách DuPont ROE và Điểm số rủi ro Altman Z-Score.",
    "Báo cáo nhận diện Top 5 rủi ro tài chính tiềm ẩn (Red Flags) và Chất lượng dòng tiền.",
    "Kế hoạch hành động cải thiện các chỉ số yếu kém trong 90-180 ngày."
  ]
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
