def greet(name, age, city):
    print(f"你好，我叫{name}，今年{age}岁，来自{city}")

# 调用函数时，实参按位置传递
greet("小明", 25, "北京")

def connect(ip,port):
    print(f"设备{ip}:{port}连接!")
 
connect(ip="127.0.0.1",port=8080)

def connect(ip,port=3306):
    print(f"设备{ip}:{port}连接!")
 
connect(ip="127.0.0.1")


# 元组打包
def test(*args):
    print(args)
 
#在调用test函数时，传入多个实参，多个实参会被打包后传递给形参
test(11,22,33,44,55)

#元组解包
#定义一个带有5个形参的函数test()
def test(a,b,c,d,e):
    print(a,b,c,d,e)
 
#在调用函数test时，传入一个包含五个元素的元组，并使用“*”解包该元组
nums = (11,22,33,44,55)
test(*nums)

#字典打包
def test(**args):
    print(args)
 
test(a=11,b=22,c=33,d=44,e=55)

#字典解包
#定义一个带有5个形参的函数test()
def test(a,b,c,d,e):
    print(a,b,c,d,e)
 
#在调用函数test时，传入一个包含五个元素的字典，并使用“**”解包该字典
nums = {"a":11,"b":22,"c":33,"d":44,"e":55}
test(**nums)

def test(a,b,c=33,*args,**kwargs):
    print(a,b,c,args,kwargs)
 
#该函数接收到实参1和实参2，这两个实参被普通参数a和b接收，剩余参数没有接收到实参，都使用默认值
test(1,2)
#该函数接收到实参1-实参3，前三个实参被普通参数a，b，和默认值参数c接收，剩余形参没有接收到实参，使用默认值
test(1,2,3)
#该函数接收到实参1-实参4，前4个实参被形参a，b，c，*args接收，*kwargs没有接收到实参，使用默认值
test(1,2,3,4)
#所有的实参被相应的形参接收
test(1,2,3,4,e=5)

def test():
    number = 10
    def test_in():
        nonlocal number
        number = 20
    test_in()
    print(number)
 
test()