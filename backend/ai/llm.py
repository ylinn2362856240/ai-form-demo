import os
import json
from openai import OpenAI
from .prompt import build_prompt

# 从环境变量获取 API Key (或者在此处手动填写以进行测试)
API_KEY = os.getenv("OPENAI_API_KEY", "your-key-here")
BASE_URL = os.getenv("OPENAI_BASE_URL", "https://api.openai.com/v1")

client = OpenAI(api_key=API_KEY, base_url=BASE_URL)

def generate_spec(text: str):
    # 如果没有有效的 Key，使用 Mock 逻辑
    if API_KEY == "your-key-here":
        return mock_generate(text)

    try:
        prompt = build_prompt(text)
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that outputs JSON only."},
                {"role": "user", "content": prompt}
            ],
            response_format={ "type": "json_object" }
        )

        content = response.choices[0].message.content
        return json.loads(content)
    except Exception as e:
        print(f"Error calling LLM: {e}")
        return mock_generate(text)

def mock_generate(text: str):
    """
    更真实的 Mock 逻辑：基于关键词匹配模拟 AI 的语义理解
    """
    # 1. 字段知识库
    field_dict = {
        "姓名": {"type": "input", "label": "姓名", "model": "name", "rules": [{"required": True, "message": "请输入姓名"}]},
        "年龄": {"type": "number", "label": "年龄", "model": "age", "default": 18},
        "性别": {"type": "select", "label": "性别", "model": "gender", "options": [{"label": "男", "value": "m"}, {"label": "女", "value": "f"}]},
        "邮箱": {"type": "input", "label": "电子邮箱", "model": "email"},
        "手机": {"type": "input", "label": "手机号", "model": "phone"},
        "商品名称": {"type": "input", "label": "商品名称", "model": "title", "rules": [{"required": True, "message": "请输入商品名称"}]},
        "价格": {"type": "number", "label": "单价", "model": "price", "default": 0},
        "数量": {"type": "number", "label": "数量", "model": "count", "default": 1},
        "日期": {"type": "input", "label": "日期", "model": "date"},
        "备注": {"type": "input", "label": "备注说明", "model": "remark"},
        "描述": {"type": "input", "label": "详细描述", "model": "description"},
    }

    # 2. 预定义场景
    scenarios = [
        {
            "keywords": ["用户", "员工", "人员", "注册", "转正", "请假"],
            "fields": ["姓名", "年龄", "性别", "手机", "日期"]
        },
        {
            "keywords": ["商品", "产品", "库存", "订单", "采购"],
            "fields": ["商品名称", "价格", "数量", "备注"]
        },
        {
            "keywords": ["反馈", "意见", "工单", "投诉"],
            "fields": ["姓名", "手机", "描述"]
        }
    ]

    result = {"form": [], "table": []}

    # 核心逻辑：
    # A. 提取明确提到的字段
    matched_fields = [k for k in field_dict.keys() if k in text]

    # B. 匹配业务场景
    matched_scenario = next((s for s in scenarios if any(kw in text for kw in s["keywords"])), None)

    # 组装字段列表
    if matched_scenario:
        # 如果匹配到场景，则使用场景预设字段，并合并用户额外提到的字段
        # 使用 list(dict.fromkeys(...)) 保持顺序并去重
        final_field_keys = list(dict.fromkeys(matched_scenario["fields"] + matched_fields))
    elif len(matched_fields) > 0:
        # 没有匹配场景但提到了字段
        final_field_keys = matched_fields
    else:
        # 兜底：提取输入的前几个字作为标题
        custom_label = text[:4] if len(text) > 2 else "自定义"
        result["form"] = [
            {"type": "input", "label": f"{custom_label}名称", "model": "title", "rules": [{"required": True, "message": "必填"}]},
            field_dict["备注"]
        ]
        result["table"] = [{"label": "名称", "prop": "title"}, {"label": "备注", "prop": "remark"}]
        return result

    # 填充结果
    for key in final_field_keys:
        f = field_dict.get(key, {"type": "input", "label": key, "model": key.lower()})
        result["form"].append(f)
        result["table"].append({"label": f["label"], "prop": f["model"]})

    return result
