from weather import get_weather, get_city_location, analyze_weather
from test import ai_analyze
def main():
    city = input("请输入你所在的城市：")
    try:
        location = get_city_location(city)
        weather = get_weather(
            location["latitude"],
            location["longitude"]
        )
        result = analyze_weather(weather)      # 获取到的天气数据返回给分析函数
        print("\n======= 测试结果 ==========")
        print("城市：", location["name"])
        print("天气类别：", result["weather_category"])
        print("温度：", result["temperature"], "度")
        print("体感温度：", result["apparent_temperature"], "度")
        print("湿度：", result["humidity"], "%")
        print("推荐菜品大类：", result["food_categories"])
        food_category = "、".join(result["food_categories"])    # 把列表形式转成字符串的形式
        # 调用AI 把城市名，天气，菜品类型传递给AI
        dishes = ai_analyze(
            location["name"],
            weather,
            food_category
        )
        print("\n=======AI美食推荐结果========")
        for dish in dishes:
            print("菜品：", dish["food_name"])
            print("推荐理由：", dish["reason"])
    except Exception as e:
        print("程序运行时出错", e)

if __name__ == "__main__":
    main()