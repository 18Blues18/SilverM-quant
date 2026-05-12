import os
import anthropic

client = anthropic.Anthropic(
    # api_key=os.environ.get("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com/anthropic",
)
message = client.messages.create(
   model="deepseek-v4-pro",
   max_tokens=1000,
   system="You are a helpful assistant.",
   messages=[
       {
           "role": "user",
           "content": [
               {
                   "type": "text",
                   "text": "Hi, how are you?"
               }
           ]
       }
   ]
)
print(message.content)