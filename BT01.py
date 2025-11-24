import numpy as np

numbers = np.array([1,2,3,4,5,6,7,8,9,10])
print("Shape: ", numbers.shape)
print("Dtype: ", numbers.dtype)

print("Chuyển đổi sang kiểu float")
float_array = numbers.astype(float)
print("Dtype: ", float_array.dtype)

numbers_array = np.array([[1,2,3],[4,5,6],[7,8,9]])
print("Shape: ", numbers_array.shape)
print("Dtype: ", numbers_array.dtype)
