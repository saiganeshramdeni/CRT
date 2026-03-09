'''ARRAYS:

 it is collection of homogeneous data elements that can store under a single variable
 python does not support arrays
  

 NUMPY:
 
It is a numerical python
It can easily access arrays
mainly used in ML(machining learning),DS(data science),AI applications

the index value starts with 0 and ends with(n-1), n-->size of the array
 

'''
''' 
import numpy as np
arr = np.array([10,20,30])
 print(arr)
 print(np.max(arr))
 print(np.min(arr))
 print(np.mean(arr))
 print(np.su(arr))
 print(np.zeros(arr))
 print(np.ones(8))
 print(np.max(5))
print( " Even numbers list is:",np.arange(2,10,2))
print( " Odd numbers list is:",np.arange(1,10,2))


n = int(input("Enter the size array:"))
ele= list(map(int,input("Enter elements").split()))
print( "Array elements are:",np.arange(ele))
'''

'''
import array
arr = array.array('i',[12,45,78,36])
print(arr,type(arr))
arr.append(40)
print(arr)
arr.append(12.45)
print(arr)
'''
import numpy
arr = numpy.array([12,45,78,36])
arr1 = numpy.array([[1,2,3],
                    [4,5,6],
                    [7,8,9]])
print(arr.shape)
print(arr1.shape)
print(arr.dtype)