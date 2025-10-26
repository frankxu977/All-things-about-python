class Cat(object):
    def __init__(self,color):
        self.color = color
    def walk(self):
        print("猫走路")
#定义继承Cat类的折耳猫类
class ScottishFold(Cat):
    pass    #关键字pass用于表示一个空的代码块
fold = ScottishFold("灰色")   #创建子类的对象
print(f"{fold.color}的折耳猫")  #用子类对象调用从父类继承来的实例属性
fold.walk()    #用子类对象调用从父类继承来的实例方法