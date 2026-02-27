import numpy as np
import time

temps_celsius = np.array([22,25,28,24,26])

temps_fahrenheit = temps_celsius *1.8 +32

print(f"Celsius: {temps_celsius}")
print(f"Fahrenheit: {temps_fahrenheit}")
print(f"Average Fahrenheit: {round(np.mean(temps_fahrenheit),1)}")


arr = np.array([85, 90, 78, 92, 88, 76, 95, 82, 89, 91, 87, 84])

print(f"Shape: {np.shape(arr)}")
print(f"Total elements: {len(arr)}")
print(f"Highest score: {np.max(arr)}")
print(f"Lowest score: {np.min(arr)}")
print(f"Range: {np.max(arr)-np.min(arr)}")

numpy_arr = np.arange(1,50001)
list_arr = list(range(1,50001))

start_np = time.time()
print(np.sum(numpy_arr))
end_np = time.time()

start_list = time.time()
print(sum(list_arr))
end_list = time.time()

n_time = round(end_np-start_np,4)
l_time = round(end_list-start_list,4)

print(f"Numpy time: {n_time} seconds")
print(f"Python time: {l_time} seconds")

print(f"NumPy is {round(l_time/n_time,1)}x faster")

