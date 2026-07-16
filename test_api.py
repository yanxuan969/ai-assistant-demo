import requests

# 你的本地 API 地址
url = "http://127.0.0.1:8000/chat"

# 要发送的消息
data = {
    "message": "给我讲一个简短的笑话"
}

# 发送 POST 请求
response = requests.post(url, json=data)

# 打印结果
if response.status_code == 200:
    print("AI 回复:", response.json()["reply"])
else:
    print("出错:", response.status_code, response.text)