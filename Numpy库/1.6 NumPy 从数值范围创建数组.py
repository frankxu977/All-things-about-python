import numpy as np
x = np.arange(10,20,2)  
print (x)

import numpy as np
a = np.linspace(10, 20,  5, endpoint =  False)  
print(a)


import numpy as np
a =np.linspace(1,10,10,retstep= True)
print(a)
# 拓展例子
b =np.linspace(1,10,10).reshape([10,1])
print(b)
