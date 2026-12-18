#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="311"
SKILL_SLUG="fnb-hotel-homestay-legal-setup"
REPO_URL="https://github.com/vbc-official/fnb-hotel-homestay-legal-setup.git"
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
  printf '  - %s: %s\n' "Quy mô công trình lưu trú" "Số tầng, tổng khối tích (m3), số lượng phòng ngủ và loại hình (khách sạn, nhà nghỉ, homestay, villa)."
  printf '  - %s: %s\n' "Hồ sơ pháp lý nhà đất" "Giấy chứng nhận quyền sử dụng đất/sở hữu nhà, hợp đồng thuê nhà công chứng (nếu thuê), giấy phép xây dựng."
  printf '  - %s: %s\n' "Thông tin chủ đầu tư/người đại diện" "Giấy phép kinh doanh (ngành nghề dịch vụ lưu trú ngắn ngày mã 5510), lý lịch tư pháp/CCCD của người đứng tên cơ sở."
  printf '  - %s: %s\n' "Dịch vụ đi kèm" "Có kinh doanh nhà hàng ăn uống, hồ bơi, spa hay bán đồ uống có cồn kèm theo hay không."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Lộ trình và danh mục 6 loại giấy phép cần thiết theo đúng quy mô Khách sạn/Homestay."
  printf '%s\n' "2. [ ] Bộ hồ sơ xin Giấy chứng nhận đủ điều kiện ANTT và hướng dẫn chuẩn bị hiện trường PCCC."
  printf '%s\n' "3. [ ] Quy trình khai báo lưu trú trực tuyến cho lễ tân (khách nội địa và khách quốc tế)."
  printf '%s\n' "4. [ ] Checklist điều kiện tối thiểu về cơ sở vật chất kỹ thuật đối với cơ sở lưu trú theo Nghị định 168/2017/NĐ-CP."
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
