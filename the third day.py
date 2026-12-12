class Message:
    def __init__(self, content):   # self ≈ this，但显式传入
        self.content = content     # 直接挂属性，无需先声明字段

m = Message("你好")
print(m.content)          # 不用 getContent()


class BaseMessage:
    def __init__(self, content):
        self.content = content

    def describe(self):             # 公共方法，子类复用
        return f"{self.role}: {self.content}"

class HumanMessage(BaseMessage):
    role = "human"

class AIMessage(BaseMessage):
    role = "ai"

for msg in [HumanMessage("讲讲装饰器"), AIMessage("好的")]:
    print(msg.describe())
# human: 讲讲装饰器
# ai: 好的

