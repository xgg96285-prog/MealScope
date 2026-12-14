import requests
#获取城市天气
def get_city_location(city):
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {
        "name": city,
        "count": 1,
        "language": "zh",   # 返回中文城市名称
        "format": "json"
    }
    response = requests.get(url, params=params, timeout=10)   # 向城市搜索接口发送get请求
    response.raise_for_status()   # 检查请求是否响应
    data = response.json()
    if not data.get("results"):
        raise ValueError("没有找到这个城市")
    location = data["results"][0]
    return {
        "name": location["name"],
        "latitude": location["latitude"],   # 纬度
        "longitude": location["longitude"]  # 经度
    }
# 获取当地实时天气
def get_weather(latitude,longitude):
    url = "https://api.open-meteo.com/v1/forecast"
    params = {"latitude": latitude,
              "longitude": longitude,
              "current": [    # 获取指定天气数据 温度，相对湿度，体感温度，降水量，当前天气代码，体感温度
                    "temperature_2m", "relative_humidity_2m", "precipitation", "weather_code", "apparent_temperature"],
              "timezone": "auto"    # 自动识别当前时区
              }
    response = requests.get(url, params=params, timeout=10)    # 向天气服务发送get请求
    response.raise_for_status()    # 检查请求是否成功
    data = response.json()    # 获取的数据转化为python字典
    return data["current"]    # 提取天气并返回
# 分析天气，确定菜品大类
def analyze_weather(weather):    # 参数weather上个函数返回的天气字典
    temperature = weather["temperature_2m"]    # 提取温度
    humidity = weather["relative_humidity_2m"]    # 提取湿度
    precipitation = weather["precipitation"]    # 提取降水量
    apparent = weather["apparent_temperature"]
    if precipitation >= 10:
        category = "rain"
    elif temperature >= 28:
        category = "hot"
    elif temperature <= 15:
        category = "cold"
    else:
        category = "normal"
    food_categories = {
        "hot": ["凉菜", "冷饮", "清爽主食"],
        "rain": ["汤类", "热食", "面食"],
        "normal": ["家常菜", "米饭套餐", "西式快餐"],
        "cold": {"火锅", "热食", "汤类"}
    }
    recommended_categories = food_categories[category]    # 根据天气从字典取出菜品大类
    return {    # 返回天气分析结果
        "weather_category": category,
        "temperature": temperature,
        "precipitation": precipitation,
        "humidity": humidity,
        "food_categories": recommended_categories,
        "apparent_temperature": apparent
    }