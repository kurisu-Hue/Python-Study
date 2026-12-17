#装饰器
def timer(fn):              # fn 是被装饰的函数
    def wrapper():
        print("开始")
        fn()                # 调用原函数
        print("结束")
    return wrapper          # 返回一个新函数
@timer
def say_hi():
    print("hi")

     # 关键一步：用返回值覆盖原名字
say_hi()



# for i in range(5):           0,1,2,3,4      对标 for(i=0;i<5;i++)
# for i in range(1, 6):        1,2,3,4,5
# for i in range(0, 10, 2):    0,2,4,6,8      第三个是步长

#for msg in messages:
    #print(msg) 类比于Java的foreach



