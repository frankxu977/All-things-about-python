from math import degrees


def test_1():
    my_list = ['p','y','t','h','o','n']
    print(my_list[1:4:2])  #获取列表my_list中索引1-4的元素，步长为2
    print(my_list[2:])   #获取列表中索引2-最后一个元素的元素
    print(my_list[:3])   #获取列表中索引0-3的元素
    print(my_list[:])  #获取列表中的所有元素



def test_2():
     my_list = ['p','y','t','h','o','n']
     my_list.insert(1,'c')
     # 确认index=1 的时候，插入c
     print(my_list)


def test3():
    li_one = [6,2,5,3]
    li_two = [7,3,5,4]
    li_three = ['python','java','php']
    
    #升序排序
    li_one.sort()
    
    #降序排序
    li_two.sort(reverse=True)
    
    #len()函数可以计算字符串的长度，按照列表中每个字符串元素的长度排序
    li_three.sort(key=len)
    
    print(li_one)
    print(li_two)
    print(li_three)

def test4():
    li_one = ['a','b','c','c','d']
    print(li_one.pop())
    print(li_one.pop(2))
    print(li_one)


def test5():
    d2 = {'A':'123','B':'135','C':'680'}
    print(d2.get('A'))