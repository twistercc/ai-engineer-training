from openai import OpenAI
from training_config import CHAT_MODEL, api_key, base_url


client = OpenAI(
    base_url=base_url(),
    api_key=api_key()
)


response = client.chat.completions.create(
    model=CHAT_MODEL,
    messages=[
        {"role": "user", "content": "Hello world!"}
    ]
)

print(response.choices[0].message.content)


# 正常会输出结果：Hello! It's great to see you. How can I assist you today?