def test1():
    # 转换进制
    data = 10
    bin_data = 0b1010
    
    print(bin(data))
    print(oct(data))
    print(int(bin_data))
    print(hex(data))

def test2():
    # 复数类型

    #定义两个复数类型的变量
    complex_demo = 1 + 2j
    complex_demo1 = 2j
    #通过real和imag属性可以获取复数的实部和虚部
    print(complex_demo.real)
    print(complex_demo.imag)

test2()