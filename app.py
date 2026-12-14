import streamlit as st
from weather import (get_weather, get_city_location, analyze_weather)
from test import ai_analyze

st.set_page_config(
    page_title="MealScope 智能美食推荐",
    layout="wide"
)

st.title("MealScope")
st.subheader("根据城市天气，发现适合你的美食")
st.write("输入城市，让AI结合当地天气和饮食文化来推荐菜品")

city = st.text_input("请输入城市名称", placeholder=" ")
if st.button("开始推荐",type="primary"):
    if not city.strip():
        st.warning("请先输入城市名")
    else:
        try:
            with st.spinner("正在获取天气并分析美食..."):
                location = get_city_location(city)
                weather = get_weather(
                    location["latitude"],
                    location["longitude"]
                )
                result = analyze_weather(weather)
                food_category = "、".join(result["food_categories"])
                dishes = ai_analyze(location["name"], weather, food_category)
            st.success(f"已为你获取{location['name']}的天气")
            st.subheader("当前天气")
            col1, col2, col3 = st.columns(3)
            col1.metric("温度", f"{result['temperature']}度")
            col2.metric("体感温度", f"{result['apparent_temperature']}度")
            col3.metric("湿度", f"{result['humidity']}%")
            st.write("天气类别：", result["weather_category"])
            st.write("菜品推荐大类：", food_category)
            st.divider()
            st.subheader("AI美食推荐")
            for index,dish in enumerate(dishes, start=1):
                with st.container(border=True):
                    st.markdown(f"###{index}.{dish['food_name']}")
                    st.write(dish["reason"])
        except Exception as e:
            st.error(f"程序运行时出错:{e}")