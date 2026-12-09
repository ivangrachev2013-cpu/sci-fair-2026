"""import numpy as np

A = np.array([[1, 2], [3, 4]])
B = np.array([[1, 2], [5, 8]])

# Output shape: (2,) -> distance between [1,2]&[4,6] and [3,4]&[5,8]
distances = np.linalg.norm(A - B, axis=1)
print(distances)
import math
A = [1, 1, 45]
B = [3, 2, 1]

def distance(a, b):
    if not len(a) == len(b):
        print("distances not equal")
        exit()
    calculation = 0.0
    for i in range(len(a)):
        calculation += ((float(a[i]) - float(b[i])) ** 2.0)
        print(f"a {float(a[i])} b {float(b[i])} (a-b) {(float(a[i]) - float(b[i])) ** 2}")
    return math.sqrt(calculation)
    #return math.sqrt((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2)

if distance(A, A) == 0:
    print("test 1 pass \n distance: " + str(distance(A, A)))
if distance(A, B) == distance(B, A):
    print("test 2 pass \n distance: " + str(distance(A, B)))"""

c = [[1, 2, 3],[4, 5, 6],[7, 8, 9]]
def print_2d(a):
    for row in a:
        for elem in row:
            print(elem)

def print_2d_by_idx(a):
    for row in range(0, len(a)):
        for elem in range(0, len(a[row])):
            print(a[row][elem])

print_2d_by_idx(c)