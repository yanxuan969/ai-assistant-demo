import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("DEEPSEEK_API_KEY")

if not API_KEY:
    raise ValueError("请在 .env 文件中设置 DEEPSEEK_API_KEY")

# 存储对话历史
messages = [
    {"role": "system", "content": "你是一个乐于助人的AI助手。"}
]


def call_deepseek(user_message):
    """带记忆的对话"""
    global messages

    # 把用户消息加入历史
    messages.append({"role": "user", "content": user_message})

    url = "https://api.deepseek.com/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }
    data = {
        "model": "deepseek-chat",
        "messages": messages,  # 把全部历史发过去
        "temperature": 0.7
    }

    try:
        response = requests.post(url, headers=headers, json=data)
        response.raise_for_status()
        result = response.json()
        reply = result["choices"][0]["message"]["content"]

        # 把 AI 回复也加入历史
        messages.append({"role": "assistant", "content": reply})
        return reply
    except requests.exceptions.RequestException as e:
        return f"调用API时出错: {e}"


if __name__ == "__main__":
    print("=" * 40)
    print("欢迎使用 DeepSeek AI 助手（带记忆）")
    print("输入 'quit' 或 'exit' 退出")
    print("输入 'clear' 清除历史记录")
    print("=" * 40)

    while True:
        user_input = input("\n你: ")
        if user_input.lower() in ["quit", "exit"]:
            print("再见！")
            break
        if user_input.lower() == "clear":
            messages = [{"role": "system", "content": "你是一个乐于助人的AI助手。"}]
            print("历史已清除 ✅")
            continue

        print("AI: ", end="")
        response = call_deepseek(user_input)
        print(response)