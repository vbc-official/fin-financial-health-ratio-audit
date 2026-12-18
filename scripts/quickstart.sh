#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="246"
SKILL_SLUG="fin-financial-health-ratio-audit"
REPO_URL="https://github.com/vbc-official/fin-financial-health-ratio-audit.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "BCTC 2-3 năm gần nhất" "Bảng Cân đối kế toán, Báo cáo Kết quả kinh doanh và Báo cáo Lưu chuyển tiền tệ."
  printf '  - %s: %s\n' "Thông tin ngành nghề" "Ngành hoạt động chính (Sản xuất, Thương mại, Dịch vụ, Xây lắp, Công nghệ) để đối chiếu chuẩn ngành (Benchmark)."
  printf '  - %s: %s\n' "Chi tiết nợ vay & Lãi vay" "Phân tách nợ vay ngắn hạn, dài hạn, chi phí lãi vay và lịch trả nợ gốc trong năm tới."
  printf '  - %s: %s\n' "Thuyết minh công nợ & Tồn kho" "Chi tiết tuổi nợ phải thu, hàng tồn kho chậm luân chuyển và các giao dịch với bên liên kết."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bảng chẩn đoán 16 chỉ số tài chính cốt lõi qua 3 năm (kèm trạng thái Xanh/Vàng/Đỏ)."
  printf '%s\n' "2. [ ] Bảng phân tách DuPont ROE và Điểm số rủi ro Altman Z-Score."
  printf '%s\n' "3. [ ] Báo cáo nhận diện Top 5 rủi ro tài chính tiềm ẩn (Red Flags) và Chất lượng dòng tiền."
  printf '%s\n' "4. [ ] Kế hoạch hành động cải thiện các chỉ số yếu kém trong 90-180 ngày."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
