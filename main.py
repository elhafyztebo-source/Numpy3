#-------------------------------------------------------------
#--Numpy => Compare Performence And Memory Use
#-------------------------------------------------------------
#_Performence
#-Memory Use
#-------------------------------------------------------------
import numpy as np 
import time
import sys

elements = 1500000

my_list1 = range(elements)
my_list2 = range(elements)

my_array1 = np.arange(elements)
my_array2 = np.arange(elements)

list_statr = time.time()
list_result = [(n1 + n2)  for n1, n2 in zip(my_list1, my_list2) ]#1er methode
print(f"List Time: {time.time() - list_statr}")
# for n1, n2 in zip(my_list1, my_list2): #2eme Methode 
#     print(n1 + n2)
print("#" * 50)
array_start = time.time()
array_result = my_array1 + my_array2
print(f"Array Time: {time.time() - array_result}")
print(list_result)
print("#" * 50)
print(array_result)

myarray = np.arange(100)
print(myarray)
print(myarray.itemsize)
print(myarray.size)
print(f"ALL Bytes: {myarray.itemsize * myarray.size}")

print("#" * 50 )

my_list = range(100)
print(sys.getsizeof(1))
print(len(my_list))

print(f"ALL Bytes: {sys.getsizeof(1) * len(my_list)}")