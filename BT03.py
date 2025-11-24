import numpy as np

random_array = np.random.randint(0, 10, size=(3, 3))
print("Giá trị lớn nhất: ", np.max(random_array))
print("Giá trị nhỏ nhất: ", np.min(random_array))
print("Tổng: ", np.sum(random_array))
print("Trung bình: ", np.mean(random_array))
print("Độ lệch: ", np.std(random_array))
print("Sum of Columns: ", np.sum(random_array, axis=0))
print("Sum of Rows: ", np.sum(random_array, axis=1))
