import numpy as np

arr = np.array([1,2,3,4])
# print(arr)

#? BUILT IN FUNCTIONS
#! Creating arrays
#* creates a 3 by 3 matrix of zeros
zeros = np.zeros((3,3))
# print(zeros)

#* creates a 2 by 4 matrix of 1s
ones = np.ones((2,4))
# print(ones)

#* creates a range of numbers with steps
range_array = np.arange(1, 10, 3)
# print(range_array)

linspace_array = np.linspace(0, 10, 3)
# print(linspace_array)



new_arr = np.array([1,2,3,4,5,6,7,8,9])
reshaped_new_arr = new_arr.reshape((3,3))
# print(reshaped_new_arr)


expanded_arr = arr[:, np.newaxis]
# print(expanded_arr)

a = np.array([1,2,3])
b = np.array([4,5,6])
# print(a + b)
# print(a * b)
# print(a / b)

arr = np.array([4,16,81])
# print(np.sqrt(arr))
# print(np.sum(arr))
# print(np.mean(arr))
# print(np.max(arr))

arr = np.array([10,20,30,40, 50])
# print(arr[2])
# print(arr[-1])
# print(arr[1:4])
# print(arr[3:])
# print(arr[:3])

matrixA = np.array([[1,2,3], [4,5,6], [7,8,9]])
# print(f"Before Transpose:\n {matrixA}")

# print(f"After transpose:\n {matrixA.T}")

matrixB = np.array([[9,8,7], [6,5,4], [3,2,1]])
print(f"Addtion of matrices: \n {matrixA + matrixB}")
print(f"Multiplication of matrices: \n {matrixA * matrixB}")