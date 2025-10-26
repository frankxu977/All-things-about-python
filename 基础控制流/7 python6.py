class Car:
    wheels = 4
    def drive(self):
        print("行驶")

 
       #定义一个类Car
class Car:
    wheels = 4
    def drive(self):
        print("行驶")
#创建Car类的对象
car = Car()
#使用对象
print(car.wheels)
car.drive()

class 学生:
    # 类属性（所有学生共享）
    学校名称 = "清华大学"
    学费标准 = 5000
    
    def __init__(self, 姓名, 年龄):
        # 实例属性（每个学生独有）
        self.姓名 = 姓名
        self.年龄 = 年龄
        self.__成绩 = 0    # 私有属性
    
    # 实例方法（需要对象调用）
    def 学习(self):
        self.__成绩 += 10
        print(f"{self.姓名}正在学习，成绩提升到{self.__成绩}")
    
    def 查看成绩(self):
        return f"{self.姓名}的成绩是{self.__成绩}"
    
    # 类方法（可以用类名或对象调用）
    @classmethod
    def 修改学费(cls, 新学费):
        cls.学费标准 = 新学费
        print(f"学费已调整为{新学费}元")
    
    # 静态方法（工具方法，不需要访问类或对象）
    @staticmethod
    def 计算平均分(成绩列表):
        return sum(成绩列表) / len(成绩列表)


        # 类属性：所有学生共享
print(学生.学校名称)    # 清华大学
print(小明.学校名称)    # 清华大学
print(小红.学校名称)    # 清华大学

# 实例属性：每个学生独有
print(小明.姓名)        # 小明
print(小红.姓名)        # 小红

# 修改类属性（影响所有学生）
学生.学校名称 = "北京大学"
print(小明.学校名称)    # 北京大学
print(小红.学校名称)    # 北京大学

# 修改实例属性（只影响当前对象）
小明.年龄 = 20
print(小明.年龄)        # 20
print(小红.年龄)        # 19（没变）



class Car:
    def __init__(self):
        self.color = "蓝色"
        print("构造方法执行，对象被创建")
    def __del__(self):
        print("析构方法执行，对象被销毁")
 
car = Car()      
print(car.color)
 
del car   #使用del语句删除对象的引用，此时会执行析构方法
print(car.color)  #这行代码因为已经销毁了对象，在使用car对象访问属性会报错


class Cat:
    def shout(self):
        print("喵喵")
class Dog:
    def shout(self):
        print("汪汪")
 
#定义一个接口，通过这个接口调用Cat类和Dog类中的shout()方法
def shout(obj):
    obj.shout()
 
cat = Cat()
dog = Dog()
shout(cat)
shout(dog)