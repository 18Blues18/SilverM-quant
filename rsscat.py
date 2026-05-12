import os
from openai import OpenAI

# 初始化客户端
# 建议将 API Key 存放在环境变量中以保证安全
client = OpenAI(
    # api_key
    base_url="https://app-cn.rsscast.io/api/model/v1"  # 注意：去掉了末尾的 /chat/completions
)

def chat_with_rsscast():
    try:
        # 发起请求
        response = client.chat.completions.create(
            model="deepseek/deepseek-v4-pro",  # 请替换为文档中提供的具体模型 ID
            messages=[
                {"role": "user", "content": "帮我分析下603916苏博特今日的走势"}
            ],
            # temperature=0.7, # 可选参数
        )
        
        # 打印回复内容
        print("AI 回复内容:")
        print(response.choices[0].message.content)

    except Exception as e:
        print(f"请求发生错误: {e}")

if __name__ == "__main__":
    chat_with_rsscast()