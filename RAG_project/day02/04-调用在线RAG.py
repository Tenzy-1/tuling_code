# import os
# from http import HTTPStatus
# from dashscope import Application
# from dotenv import load_dotenv
# load_dotenv()
#
# response = Application.call(
#     # 若没有配置环境变量，可用百炼API Key将下行替换为：api_key="sk-xxx"。但不建议在生产环境中直接将API Key硬编码到代码中，以减少API Key泄露风险。
#     api_key=os.getenv("api_key"),
#     app_id='5d1496ea1e8e4e8ea1c9de7fab2b9d26',# 替换为实际的应用 ID
#     prompt='公司的请假流程')
#
# if response.status_code != HTTPStatus.OK:
#     print(f'request_id={response.request_id}')
#     print(f'code={response.status_code}')
#     print(f'message={response.message}')
#     print(f'请参考文档：https://help.aliyun.com/zh/model-studio/developer-reference/error-code')
# else:
#     print(response.output.text)


import os
from http import HTTPStatus
from dashscope import Application
from dotenv import load_dotenv

load_dotenv()

response = Application.call(
    # 若没有配置环境变量，可用百炼API Key将下行替换为：api_key="sk-xxx"。但不建议在生产环境中直接将API Key硬编码到代码中，以减少API Key泄露风险。
    api_key=os.getenv("DASHSCOPE_API_KEY"),
    app_id='9a48b46d13c94c1f9044db8fe79b7537',# 替换为实际的应用 ID
    prompt='公司的请假流程是什么?'
)

if response.status_code != HTTPStatus.OK:
    print(f'request_id={response.request_id}')
    print(f'code={response.status_code}')
    print(f'message={response.message}')
    print(f'请参考文档：https://help.aliyun.com/zh/model-studio/developer-reference/error-code')
else:
    print(response.output.text)