def count_calls(fn):
    def wrapper(*args, **kwargs):
        print("开始计数")
        result = fn(*args, **kwargs)   # 参数转交，并接收返回值
        print("加1")
        return result                  # 把结果交出去
    return wrapper


@count_calls
def sum_numbers(a):
    a += 1
    return a


print(sum_numbers(9))

