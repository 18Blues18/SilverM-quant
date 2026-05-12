from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1/",
    api_key="ollama",  # 必须填，但 Ollama 不校验
)

response = client.chat.completions.create(
    model="deepseek-v4-pro",  # 替换为你本地 pull 的模型
    messages=[{"role": "user", "content": "你好，请自我介绍"}],
)

print(response.choices[0].message.content)
