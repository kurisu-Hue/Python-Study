messages = [
    {"role": "system", "content": "你是助手"},
    {"role": "user", "content": "你好"},
    {"role": "assistant", "content": "你好！"},
]
for i, msg in enumerate(messages):
    if msg["role"] == "user":
        continue
    print(f"[{i}] 用户说：{msg['content']}")
