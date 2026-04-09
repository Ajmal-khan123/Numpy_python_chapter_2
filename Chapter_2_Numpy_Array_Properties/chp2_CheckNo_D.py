# print("Required the size of the array")
import numpy as np
arr_2d=np.array([[34,23,23],
                 [45,56,43]])
# print(arr_2d.shape)
# (2, 3) ___The result of the given matrix is 2_Rows and 3_column


#________________-------------------------------------_________________________________-------------



# Now we will find the size of the array
arr_2d=np.array([[34,23,23],
                 [45,56,43]])
# print(arr_2d.size)

# ___Result =6
#________________-------------------------------------_________________________________-------------

# Now we will find the number of dimension

# arr_2d=np.array([[34,23,23],
#                  [45,56,43]])

Arr_3D=np.array([[[1,28,3],
                 [1,2,30],
                 [30,4,7]]])

# print(Arr_3D.ndim)

#______/\___\/------\/___/\_____Now we will check the datatype of array

#________________-------------------------------------_________________________________-------------




print(Arr_3D.dtype)

#Result [/Nabil_Ajmal khan/OneDrive/Desktop/Numpy/Chapter_2_Numpy_Array_Properties/chp2_CheckNo_D.py"
# int64]


#________________-------------------------------------_________________________________-------------

#____Array multiplication with specific number

arrForMul=np.array([10,34,23,54,65])
print(arrForMul*2)
print(arrForMul/2)
print(arrForMul+2)
print(arrForMul-2)


#___The Resulted matrix

# [ 20  68  46 108 130]
# [ 5.  17.  11.5 27.  32.5]
# [12 36 25 56 67]
# [ 8 32 21 52 63]


#________________-------------------------------------_________________________________-------------
# Now we will use the aggregate function

# 1) Sum
# 2) Min
# 3) Max
# 4) var
# 5) std
# 6) Med
# 7) Mean


arr_agr_Function=np.array([10,20,30,40,50])
print("The sum of the array=",np.sum(arr_agr_Function))
print("The Minimum value of the =",np.min(arr_agr_Function))
print("The Maximum  value of the array=",np.max(arr_agr_Function))
print("The Variance in the array =",np.var(arr_agr_Function))
print("The standard deviation of the array=",np.std(arr_agr_Function))
print("The median  value of the =",np.med(arr_agr_Function))
print("The mean of the array=",np.mean(arr_agr_Function))






