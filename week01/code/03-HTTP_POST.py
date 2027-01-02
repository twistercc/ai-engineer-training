import http.client
from urllib.parse import urlsplit
import json
from training_config import CHAT_MODEL, api_key, base_url


endpoint = urlsplit(base_url())
conn = http.client.HTTPSConnection(endpoint.netloc)
payload = json.dumps({
   "model": CHAT_MODEL,
   "messages": [
      {
         "role": "user",
         "content": "晚上好"
      }
   ],
   "max_tokens": 1688,
   "temperature": 0.5,
   "stream": False
})

headers = {
   'Content-Type': 'application/json',
   'Authorization': f'Bearer {api_key()}'
}
conn.request("POST", f"{endpoint.path}/chat/completions", payload, headers)
res = conn.getresponse()
data = res.read()

# 打印原始响应
print("原始响应:")
print(data.decode("utf-8"))

# 解析JSON并提取消息内容
response_json = json.loads(data.decode("utf-8"))
message_content = response_json['choices'][0]['message']['content']
print("\n提取的消息内容:")
print(message_content)
