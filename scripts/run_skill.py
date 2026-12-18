#!/usr/bin/env python3
"""Python runner and input validator for fin-financial-health-ratio-audit."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
