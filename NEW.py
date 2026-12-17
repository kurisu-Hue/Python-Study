def greet():
    print("hi")
    a=4

f = greet# 函数赋值给变量——注意没括号，不是调用
f()            # hi —— 现在 f 和 greet 是同一个函数


def outer(name):
    def inner():
        print(name)     # inner 记住了外层的 name
    return inner

f = outer("老大")
f()                     # 老大

