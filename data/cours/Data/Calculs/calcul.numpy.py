import numpy as np

list_py = [1,2,3]
#print(list_py + list_py, "\n")

T = np.array([
    [10, 20, 30],
    [14, 15, 16],
    [17, 18, 20]
])
#print(T+T, "\n")
#print("T = ", T); #print(type(T), "\n")

a = T[0, 0]; b = T[1, 1]; c = T[2, 2];print(a+b+c)




print(T.shape)# pour connaitre la forme du tableau



