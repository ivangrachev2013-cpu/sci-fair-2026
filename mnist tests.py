import numpy as np
import matplotlib.pyplot as plt
import random
import math

from numpy.ma.core import minimum

data = np.load("mnist.npz")

x_train = data["x_train"] # x_train[123], y_train[123]
y_train = data["y_train"]
x_test = data["x_test"]   # x_test[123], y_test[123]
y_test = data["y_test"]

print(x_train.shape)
print(y_train.shape)
print(x_train[0].shape)

index = random.randint(0, len(x_train)-1)

"""plt.imshow(x_train[index], cmap="gray")
plt.title(f"Digit: {y_train[index]}, Index: {index}")
plt.show()
"""
def to_1d(a):
    a_1d = []
    for row in range(0, len(a)):
        for elem in range(0, len(a[row])):
            a_1d.append(a[row][elem])
    return a_1d

def distance_old(a, b):
    a_1d = to_1d(a)
    b_1d = to_1d(b)

    if not len(a_1d) == len(b_1d):
        exit()
    calculation = 0.0
    for i in range(len(a_1d)):
        calculation += ((float(a_1d[i]) - float(b_1d[i])) ** 2.0)
    return math.sqrt(calculation)

def distance(a, b):
    diff = a.astype(np.float32) - b.astype(np.float32)
    return np.sum(diff * diff)


d1 = distance(x_train[0], x_train[0])
if d1 == 0:
    print("test completed (1)")
print("d1: ", d1)

d2 = distance(x_train[0],x_train[1])
d3 = distance(x_train[1],x_train[0])
if d2 == d3:
    print("test completed (2)")
print("d2: ", d2)
print("d3: ", d3)


def recognize_number_old(image_to_recognize, train_data_length):
    euc_distances_avg = [0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]
    euc_distances_avg_count = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]


    for train_imgs in range(0, train_data_length):
        train_label = y_train[train_imgs]
        euc_distances_avg_count[train_label] += 1
        euc_distances_avg[train_label] += distance(image_to_recognize, x_train[train_imgs])/euc_distances_avg_count[train_label]

    print(euc_distances_avg)
    for i in range(0, len(euc_distances_avg)):
        if euc_distances_avg[i] == min(euc_distances_avg):
            return i


def recognize_number(image_to_recognize, train_data_length):
    min_distance = 99999999999999999999999999999999999.0
    min_distance_index = 0
    for train_imgs in range(0, train_data_length):
        if distance(image_to_recognize, x_train[train_imgs]) < min_distance:
            min_distance = distance(image_to_recognize, x_train[train_imgs])
            min_distance_index = train_imgs

    print(min_distance_index, min_distance)
    return y_train[min_distance_index]




rec_count = 0
fail_count = 0
for i in range(50):
    rand_test_idx = random.randint(0, len(x_test)-1)
    recd_num = recognize_number(x_test[rand_test_idx], 60000)
    if y_test[rand_test_idx] == recd_num:
        rec_count += 1
    else:
        fail_count += 1

print(f"percentage {rec_count / (rec_count + fail_count) * 100}% pass {rec_count} fail {fail_count}")

#print("hypothesys:      ", recognize_number(x_test[rand_test_idx], 1000))
#print("Test data labeL: ", y_test[rand_test_idx])

    # euc_distance[N], _average_ euc distance from image_to_recognize to train_data's N'th digit subgroup
