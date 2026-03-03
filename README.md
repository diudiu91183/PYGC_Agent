# 平遥古城 AI 导游

一个基于 Streamlit 构建的交互式网页应用，旨在为游客提供智能化的平遥古城导览服务。

## 功能特性

- **AI 对话导游**: 用户可以与内置的 AI 助手进行自然语言对话，获取关于平遥古城的历史、文化和景点信息。
- **多语言支持**: AI 助手能够识别并使用用户所用的语言进行回答。
- **沉浸式界面**: 应用采用定制化的 CSS 样式，结合平遥古城的背景图片，营造身临其境的体验。
- **多轮对话**: 支持连续的问答交互，提供流畅的沟通体验。

## 技术栈

- **前端**: [Streamlit](https://streamlit.io/)
- **AI 服务**: [阿里云百炼平台](https://www.aliyun.com/product/bailian) (通过 DashScope SDK 调用)
- **编程语言**: Python

## 项目结构

```
travel-bailian-lowcode-v3/
├── main.py           # Streamlit 主应用入口
├── agent.py          # AI 服务调用逻辑封装
├── task_prompt.md    # 任务提示词与开发说明
├── static/           # 静态资源文件 (如背景图片)
└── README.md         # 项目说明文档
```

## 安装与运行

1.  **克隆项目**:
    ```bash
    git clone <your_repository_url>
    cd travel-bailian-lowcode-v3
    ```

2.  **创建虚拟环境 (推荐)**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **安装依赖**:
    ```bash
    pip install streamlit dashscope
    ```

4.  **配置 API Key**:
    请在 `main.py` 和 `agent.py` 中配置您的阿里云 `DASHSCOPE_API_KEY` 环境变量，或直接填入 API Key。

5.  **启动应用**:
    ```bash
    streamlit run main.py
    ```
    应用启动后，通常可以在浏览器中访问 `http://localhost:8501` 来使用。

## 注意事项

- 本项目中的 `sk-7b05a65d0ec844d2878a153e50c8d92c` 为示例 API Key，请勿在生产环境中使用。
- 项目依赖于 `static/bei.jpg` 作为背景图，请确保该文件存在。