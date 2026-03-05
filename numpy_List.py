import time
import numpy as np


size = 1_000_000

# Python List
start_time = time.time()
python_list = list(range(size))
python_result = [x * 2 for x in python_list]
end_time = time.time()

list_time = end_time - start_time
print("Python List Time:", list_time)


# NumPy Array
start_time = time.time()
numpy_array = np.arange(size)
numpy_result = numpy_array * 2
end_time = time.time()

numpy_time = end_time - start_time
print("NumPy Array Time:", numpy_time)