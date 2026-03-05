import os
import base64
import streamlit as st
from http import HTTPStatus
from dashscope import Application

# 将图片转换为base64
def get_image_base64(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()

# 获取图片的base64编码
bg_image_base64 = get_image_base64('static/bei.jpg')

# 使用CSS设置标题字体为楷体，增大字号并设置颜色为深红色，居中显示，以及背景图片和聊天框样式
css = f'''
<style>
    .custom-title {{
        font-family: KaiTi, serif;
        text-align: center;
        font-size: 4em; /* 进一步增大字号 */
        color: #8B0000; /* 深红色 */
        font-weight: bold;
        width: 100%;
        position: relative;
        z-index: 1;
    }}
    
    /* 设置背景图片 */
    .stApp {{
        background-image: url("data:image/jpg;base64,{bg_image_base64}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }}
    body {{
        background-image: url("data:image/jpg;base64,{bg_image_base64}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
        background-attachment: fixed;
        margin: 0;
        padding: 0;
        min-height: 100vh;
    }}
    .stApp {{
        background-color: transparent;
    }}
    
    /* 设置聊天对话框为白色底色 */
    .stChatMessage {{
        background-color: white;
        border-radius: 8px;
        padding: 5px;
        margin-bottom: 5px;
    }}
    
    /* 固定标题在页面顶部 */
    .fixed-title {{
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        background-color: transparent;
        z-index: 999;
        padding: 120px;
        text-align: center;
    }}
    
    /* 聊天容器样式 */
    .block-container {{
        margin-top: 300px;
        max-height: 40vh;
        overflow-y: auto;
    }}
    
    /* 设置输入框及其容器背景为透明 */
    div.stChatInput > textarea {{
        background-color: transparent !important;
    }}
    [data-testid="stChatInputContainer"] {{
        position: fixed;
        bottom: 0;
        left: 0;
        width: 100%;
        z-index: 998;
        padding: 10px;
    }}
</style>
'''

st.markdown(css, unsafe_allow_html=True)

# 固定标题在页面顶部
st.markdown(
    """
    <div class="fixed-title custom-title">平遥古城欢迎您</div>
    """,
    unsafe_allow_html=True
)

# 初始化对话历史
if "messages" not in st.session_state:
    st.session_state.messages = [{"role": "assistant", "content": "您好，我是您的专属AI导游，熟知平遥古城的一砖一瓦与晋商传奇。请问您想了解什么？尽管问我吧！🏯"}]

# 创建一个容器来存放所有对话内容
chat_container = st.container()



    # 显示对话历史
for message in st.session_state.messages:
    if message["role"] == "user":
            # 用户消息右对齐
        st.markdown(f'<div style="display: flex; justify-content: flex-end; margin-bottom: 10px;"><div class="stChatMessage" style="background-color: white; border-radius: 8px; padding: 5px; margin-bottom: 5px; max-width: 70%;">👤 {message["content"]}</div></div>', unsafe_allow_html=True)
    else:
        # AI消息左对齐
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# 获取用户输入
if prompt := st.chat_input("请输入您的问题"):
    # 添加用户消息到历史
    st.session_state.messages.append({"role": "user", "content": prompt})
    
    # 显示用户消息（右对齐）
    st.markdown(f'<div style="display: flex; justify-content: flex-end; margin-bottom: 10px;"><div class="stChatMessage" style="background-color: white; border-radius: 8px; padding: 5px; margin-bottom: 5px; max-width: 70%; max-height: 30vh; overflow-y: auto;">👤 {prompt}</div></div>', unsafe_allow_html=True)

    # 调用 agent.py 中的逻辑获取 AI 回复
    with st.chat_message("assistant"):
        with st.spinner("正在思考..."):
            try:
                response = Application.call(
                    api_key= "sk-7b05a65d0ec844d2878a153e50c8d92c",
                    app_id='c661b192997d459c817e2d22d7992e50',
                    prompt=prompt
                )

                if response.status_code == HTTPStatus.OK:
                    ai_response = response.output.text
                else:
                    ai_response = f"请求失败，请参考文档：https://help.aliyun.com/zh/model-studio/developer-reference/error-code"
                    st.error(f'Code: {response.status_code}, Message: {response.message}')

            except Exception as e:
                ai_response = f"发生错误: {str(e)}"
                st.error(ai_response)

        st.markdown(ai_response)
        st.session_state.messages.append({"role": "assistant", "content": ai_response})
