import numpy as np 

a = np.array([1,2,3])  
print (a)


# 多于一个维度  
a = np.array([[1,  2],  [3,  4]])  
print (a)

# 最小维度
a = np.array([1, 2, 3, 4, 5], ndmin =  2)  
print (a)

# dtype 参数  
a = np.array([1,  2,  3], dtype = complex)  
print (a)


np.array(7).shape                 # ()          标量
np.array(7, ndmin=1).shape        # (1,)        补成 1D
np.array(7, ndmin=2).shape        # (1, 1)      补成 2D
np.array([1, 2, 3], ndmin=2).shape  # (1, 3)    原 1D，前面补一轴
np.array([1, 2, 3], ndmin=3).shape  # (1, 1, 3) 再多补一轴

