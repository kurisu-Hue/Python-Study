config = {"model": "gpt-4", "temperature": 0.7}

for key in config:                    # 遍历键
    print(key)

for value in config.values():         # 遍历值
    print(value)

for key, value in config.items():     # 遍历键值对，对标 entrySet()
    print(f"{key} = {value}")
