import json
from openai import OpenAI

def ai_analyze(city,weather_data,food_category):
    # api基础配置
    API_URL = "https://dashscope.aliyuncs.com/compatible-mode/v1"
    API_KEY = "你的api_keyg"
    Model = "qwen4-max"
    # 创建客户端
    client = OpenAI(api_key=API_KEY,
                    base_url=API_URL)
    prompt = f"""
    你是一名美食助手，请根据当地饮食文化和天气推荐菜品：
    城市:{city}
    天气信息:{weather_data}
    菜品大类:{food_category}
    要求：
    1、根据当前城市的饮食文化特色
    2、结合现在的天气情况来推荐菜品
    3、推荐3到5道具体的外卖平台菜品
    4、推荐的菜品应该真实存在
    5、为每道菜品推荐提供简洁理由
    输出要求：请严格按照JSON格式返回，不要添加额外的Markdown板块。
    {{
        "recommendations":[{{
            "food_name":"菜品名称",
            "reason":"推荐理由"
        }}]
    }}
"""
    # 整理请求参数
    data = {
        "model": Model,
        "messages": [{
            "role": "system",
            "content": "你是一名专业的智能美食推荐助手。"
        },
            {"role": "user",
             "content": prompt
             }
        ],
        "temperature": 0.7,
        "response_format": {
            "type": "json_object"
        }
    }
    # 调用API,向AI发送请求
    response = client.chat.completions.create(**data)
    # 解析AI返回的JSON数据
    result = json.loads(response.choices[0].message.content)
    # 提取推荐菜品
    dishes = result["recommendations"]
    return dishes
