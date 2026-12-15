MealScope 🍽️

基于天气数据与大语言模型的 AI 美食推荐应用

项目简介

MealScope 是一个基于 Python 和 Streamlit 开发的 AI 美食推荐应用。

项目通过获取城市天气信息，结合当地天气与饮食文化，调用阿里云百炼 Qwen 大语言模型，为用户生成菜品推荐，并通过 Web 页面展示结果。

核心功能

- 城市天气信息获取
- 天气数据分析
- 基于地区和天气的菜品推荐
- 调用 Qwen API 生成 AI 推荐内容
- Streamlit 网页交互展示

技术栈

- Python
- Streamlit
- Requests
- OpenAI SDK
- 阿里云百炼 Qwen API
- JSON

项目结构

MealScope/
├── app.py
├── weather.py
├── test.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md

本地运行

1. 克隆项目：

git clone https://github.com/xgg96285-prog/MealScope.git

2. 安装依赖：

pip install -r requirements.txt

3. 配置 API Key：

在项目根目录创建 ".env" 文件，并填写：

DASHSCOPE_API_KEY=你的API_KEY

4. 启动项目：

streamlit run app.py

后续优化方向

- 优化天气数据获取与异常处理
- 优化 AI 推荐结果解析
- 增加菜品图片展示
- 改进前端交互体验