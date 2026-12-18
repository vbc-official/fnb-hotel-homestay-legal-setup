import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
