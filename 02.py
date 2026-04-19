import numpy as np
data_type = np.dtype([('name', 'S15'), ('age', 'int'), ('height', 'float')])
students_details = np.array([('James', 5, 48.5), ('Nail', 6, 52.5), ('Paul', 5, 42.10), ('Pit', 5, 40.0)])
students = np.array(students_details, dtype=data_type)
print("Original Array : ")
print(students)
print("Sorted Array : ")
print(np.sort(students, order='height'))