def greet(name: str, greeting: str = "你好") -> str:
    return f"{greeting}，{name}"

print(greet("老大"))                 # 你好，老大
print(greet("老大", "嗨"))           # 嗨，老大
print(greet(greeting="Yo", name="老大"))  # 关键字参数，顺序随便

