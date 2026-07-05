
import numpy as np
data_type = [('Name','S15'),('class',int), ('height ',float)]
student_details = [('James', 5 , 48.5),('Nail', 6 ,52.5),('Paul', 5, 42.10),('Pit', 5,40.11)]
#create a structed array
students = np.array(student_details, dtype=data_type)
print("Original array:")
print(students)
print("Sort by Height")
print(np.sort(students, order='height '))

                   

