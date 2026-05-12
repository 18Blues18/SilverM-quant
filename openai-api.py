from openai import OpenAI

# 1. 在这里正确配置你的 API Key 和 Base URL
client = OpenAI(
    base_url="https://api.openai.com/v1"
)

# 2. 上传你的代码文件
file = client.files.create(
    file=open("ds.py", "rb"),
    purpose="user_data"
)

# 3. 发起响应请求
# 注意：确保你的 API 权限支持 gpt-5.5，如果报错请改回 gpt-4o
# response = client.responses.create(
#     model="gpt-4o", 
#     input=[
#         {
#             "role": "user",
#             "content": [
#                 {
#                     "type": "input_file",
#                     "file_id": file.id,
#                 },
#                 {
#                     "type": "input_text",
#                     "text": "What's wrong with this code?",
#                 },
#             ]
#         }
#     ]
# )

response = client.responses.create(
    model="gpt-5.5", 
    input=[
        # 预设 System Prompt，强制中文回复
        {
            "role": "system",
            "content": [
                {
                    "type": "input_text",
                    "text": "你是一个资深的 QA 自动化专家。请始终使用中文回复。你的分析需要逻辑清晰，重点突出。"
                }
            ]
        },
        {
            "role": "user",
            "content": [
                {
                    "type": "input_file",
                    "file_id": file.id,
                },
                {
                    "type": "input_text",
                    "text": "请分析这段代码中的潜在 Bug，并给出优化建议，请用中文回答。",
                },
            ]
        }
    ]
)

# 4. 打印输出
print(response.output_text)