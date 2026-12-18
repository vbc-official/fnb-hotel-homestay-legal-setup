#!/usr/bin/env python3
"""Python runner and input validator for fnb-hotel-homestay-legal-setup."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "311",
  "slug": "fnb-hotel-homestay-legal-setup",
  "title": "Hoàn thiện pháp lý Khách sạn, Homestay (ANTT, PCCC, khai báo lưu trú)",
  "description": "Hướng dẫn đầy đủ thủ tục pháp lý để đưa cơ sở lưu trú (Khách sạn, Homestay, Căn hộ dịch vụ, Villa) vào hoạt động hợp pháp tại Việt Nam: đăng ký kinh doanh, giấy phép An ninh trật tự (ANTT), thẩm duyệt/nghiệm thu PCCC, khai báo lưu trú và xếp hạng sao.",
  "category": "F&B, Nhà hàng, Khách sạn & Du lịch",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Quy mô công trình lưu trú",
      "detail": "Số tầng, tổng khối tích (m3), số lượng phòng ngủ và loại hình (khách sạn, nhà nghỉ, homestay, villa)."
    },
    {
      "field": "Hồ sơ pháp lý nhà đất",
      "detail": "Giấy chứng nhận quyền sử dụng đất/sở hữu nhà, hợp đồng thuê nhà công chứng (nếu thuê), giấy phép xây dựng."
    },
    {
      "field": "Thông tin chủ đầu tư/người đại diện",
      "detail": "Giấy phép kinh doanh (ngành nghề dịch vụ lưu trú ngắn ngày mã 5510), lý lịch tư pháp/CCCD của người đứng tên cơ sở."
    },
    {
      "field": "Dịch vụ đi kèm",
      "detail": "Có kinh doanh nhà hàng ăn uống, hồ bơi, spa hay bán đồ uống có cồn kèm theo hay không."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Đăng ký ngành nghề kinh doanh và kiểm tra điều kiện quy hoạch",
      "actions": [
        "Thành lập Doanh nghiệp hoặc Hộ kinh doanh có mã ngành 5510 (Dịch vụ lưu trú ngắn ngày) tại địa điểm dự kiến kinh doanh.",
        "Kiểm tra pháp lý căn hộ chung cư: lưu ý Luật Nhà ở cấm sử dụng căn hộ chung cư vào mục đích không phải để ở (trừ căn hộ dịch vụ/condotel được cấp phép mục đích thương mại dịch vụ)."
      ]
    },
    {
      "stepTitle": "Hoàn thiện hồ sơ và điều kiện Phòng cháy chữa cháy (PCCC)",
      "actions": [
        "Phân loại quy mô công trình theo Nghị định 50/2024/NĐ-CP để xác định: cơ sở thuộc diện phải thẩm duyệt thiết kế & nghiệm thu PCCC hay cơ sở lập hồ sơ quản lý PCCC tại công an cấp huyện/xã.",
        "Trang bị đầy đủ bình chữa cháy, đèn exit, sơ đồ thoát nạn, hệ thống báo cháy tự động, lối thoát nạn thứ 2 và tập huấn nghiệp vụ PCCC cho nhân viên."
      ]
    },
    {
      "stepTitle": "Xin Giấy chứng nhận đủ điều kiện về An ninh trật tự (ANTT)",
      "actions": [
        "Chuẩn bị hồ sơ theo Nghị định 96/2016/NĐ-CP & 56/2023/NĐ-CP gồm: Văn bản đề nghị, Giấy phép kinh doanh, Hồ sơ PCCC hợp lệ, Bản khai lý lịch và Phiếu lý lịch tư pháp của người chịu trách nhiệm về ANTT.",
        "Nộp hồ sơ trực tuyến qua Cổng dịch vụ công Bộ Công an hoặc trực tiếp tại Phòng PC06 / Công an cấp huyện tùy quy mô."
      ]
    },
    {
      "stepTitle": "Thông báo đủ điều kiện cơ sở vật chất và đăng ký tài khoản khai báo lưu trú",
      "actions": [
        "Gửi văn bản thông báo thời điểm bắt đầu kinh doanh đến Sở Du lịch / Sở Văn hóa, Thể thao và Du lịch chậm nhất 15 ngày trước khi hoạt động.",
        "Đăng ký tài khoản khai báo lưu trú trực tuyến (ASM / Cổng dịch vụ công) với Công an địa phương để thực hiện khai báo 100% khách Việt Nam và khách nước ngoài ngay khi check-in."
      ]
    },
    {
      "stepTitle": "Xin giấy phép phụ trợ và xếp hạng sao (nếu có nhu cầu)",
      "actions": [
        "Hoàn thiện thêm Giấy chứng nhận ATTP (nếu phục vụ ăn sáng/nhà hàng) và Giấy phép bán lẻ rượu/bia (nếu có quầy bar).",
        "Đăng ký thẩm định xếp hạng 1-5 sao (mang tính tự nguyện theo Luật Du lịch 2017) nếu muốn sử dụng danh hiệu sao để quảng bá hợp pháp."
      ]
    }
  ],
  "rules": [
    "Thứ tự pháp lý bắt buộc: Giấy phép kinh doanh -> Hồ sơ/Nghiệm thu PCCC -> Giấy chứng nhận đủ điều kiện ANTT -> Thông báo hoạt động với Sở Du lịch.",
    "Nghĩa vụ khai báo lưu trú: Phải thực hiện ngay trong ngày hoặc trước 23h00 cùng ngày khách đến lưu trú (nếu khách đến sau 23h00 thì khai báo trước 08h00 sáng hôm sau).",
    "Quy định về hạng sao: Tuyệt đối không tự ý gắn '3 sao', '4 sao', '5 sao' trên biển hiệu hoặc OTA khi chưa có Quyết định công nhận hạng cơ sở lưu trú du lịch của cơ quan có thẩm quyền."
  ],
  "pitfalls": [
    "Ký hợp đồng thuê tòa nhà nguyên căn rồi sửa sang xong mới phát hiện tòa nhà không đạt chuẩn lối thoát nạn PCCC, không thể xin được giấy phép ANTT.",
    "Quên khai báo lưu trú cho khách nước ngoài hoặc khai báo trễ hạn dẫn đến bị xử phạt hành chính nặng theo Nghị định 144/2021/NĐ-CP.",
    "Cho thuê homestay trong chung cư để ở thông thường dẫn đến bị ban quản trị và chính quyền địa phương đình chỉ hoạt động."
  ],
  "checklist": [
    "Lộ trình và danh mục 6 loại giấy phép cần thiết theo đúng quy mô Khách sạn/Homestay.",
    "Bộ hồ sơ xin Giấy chứng nhận đủ điều kiện ANTT và hướng dẫn chuẩn bị hiện trường PCCC.",
    "Quy trình khai báo lưu trú trực tuyến cho lễ tân (khách nội địa và khách quốc tế).",
    "Checklist điều kiện tối thiểu về cơ sở vật chất kỹ thuật đối với cơ sở lưu trú theo Nghị định 168/2017/NĐ-CP."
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
