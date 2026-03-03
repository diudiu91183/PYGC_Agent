"""
远航的AI学习之旅
app -

Author: Administrator --Mike Yang
Date: 2026/3/3
"""

import os
from http import HTTPStatus
from dashscope import Application
response = Application.call(
    # 若没有配置环境变量，可用百炼API Key将下行替换为：api_key="sk-xxx"。但不建议在生产环境中直接将API Key硬编码到代码中，以减少API Key泄露风险。
    # api_key=os.getenv("DASHSCOPE_API_KEY"),
    api_key= "sk-7b05a65d0ec844d2878a153e50c8d92c",
    app_id='c661b192997d459c817e2d22d7992e50',# 替换为实际的应用 ID
    prompt='地址在哪里？')

if response.status_code != HTTPStatus.OK:
    print(f'request_id={response.request_id}')
    print(f'code={response.status_code}')
    print(f'message={response.message}')
    print(f'请参考文档：https://help.aliyun.com/zh/model-studio/developer-reference/error-code')
else:
    print(response.output.text)