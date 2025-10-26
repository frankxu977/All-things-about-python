def test_1():
    value = 10
    format = '我今年%d岁'
    print(format % value)

#%d 整数站位符  decimal 告诉python要在这个位置插入一个整数 
#%s 字符串站位符  string 告诉python要在这个位置插入一个字符串


def test_2():
    name = '张浅'
    age = 27
    address = '地球中国'
    print("---------------------------")
    print("姓名:%s" % name)
    print("年龄:%d岁\n家庭住址:%s" % (age,address))
    # 使用多个格式符进行格式化操作时，替换的数据要以元组的形式存储
    print("---------------------------")


def test_3():
    name = '张浅'
    string = '姓名:{}'
    print(string.format(name))

def test_4():
    name = '张浅'
    age = 23
    string = '姓名:{1}\n年龄:{0}'
    print(string.format(age,name))

def test_5():
    name = '张浅'
    age = 23
    weight = 65
    string = '姓名:{name}\n年龄:{age}\n体重:{weight}kg'
    print(string.format(name=name,weight=weight,age=age))

def test_6():   #字符串查找
    string = 'hello world'
    print(string.find('world'))
    print(string.find('python'))

def test_7():   #字符串替换
    string = 'hello world'
    print(string.replace('world','python'))
    print(string.replace('world','python',1))

def test_8():   #字符串分割 
    string = 'hello world'
    print(string.split())
    print(string.split('o'))
    print(string.split('o',1))


def test_9():   #删除字符串中的指定字符
    string = '  hello world  '
    print(string.strip())
    # 去除首尾空格
    print(string.lstrip())
    # 去除首部空格
    print(string.rstrip())
    # 去除尾部空格


def test_10():   #字符串大小写转换
    string = 'hello world'
    print(string.upper())
    print(string.lower())
    print(string.capitalize())
    print(string.title())


def test_11():   #字符串对齐
    string = 'hello world'
    print(string.center(20))
    # 居中对齐
    print(string.ljust(20))
    # 左对齐
    print(string.rjust(20))
    # 右对齐    


test_11()