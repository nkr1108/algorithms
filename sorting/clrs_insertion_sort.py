# this code provides clrs version of insertion sort - created by Nirmal - 31st Dec 2026
# insertion sort is efficient for smaller arrays
# time complexity
#  best case omega(n)
#  worst case omega(n^2) - two loops are running
# space complexity omega(n) - since sorting same array

def insertion_sort_clrs(A):
    for j in range(1,len(A)):
        key = A[j]
        i = j - 1
        while i >= 0 and A[i] > key:
            A[i+1] = A[i]
            i = i - 1
        A[i+1] = key

arr = [5,2,4,6,1,3]
print("Before Sort",arr)
insertion_sort_clrs(arr)
print("After Sort ",arr)

# second implementation - slight variation from earlier one and not using key

def insertion_sort_swap(A):
    for j in range(1, len(A)):
        i = j - 1
        while i >= 0 and A[i] > A[i+1]:
            A[i], A[i+1] = A[i+1], A[i]
            i = i - 1

arr = [9,6,5,3,1]
print("Before Sort v2",arr)
insertion_sort_swap(arr)
print("After Sort v2",arr)

# Now compare both functions on large array

import random
import time

# generate large random input

n = 10000

A = [random.randint(1,100000) for _ in range(n)]

A1 = A.copy()
A2 = A.copy()

start = time.perf_counter()
insertion_sort_clrs(A1)
end = time.perf_counter()

print("clrs time", end - start)

start = time.perf_counter()
insertion_sort_swap(A2)
end = time.perf_counter()

print("swap time", end - start)

n = 20000

A = [random.randint(1,100000) for _ in range(n)]

A1 = A.copy()
A2 = A.copy()

start = time.perf_counter()
insertion_sort_clrs(A1)
end = time.perf_counter()

print("clrs time", end - start)

start = time.perf_counter()
insertion_sort_swap(A2)
end = time.perf_counter()

print("swap time", end - start)


# Output
# Before Sort [5, 2, 4, 6, 1, 3]
# After Sort  [1, 2, 3, 4, 5, 6]
# Before Sort v2 [9, 6, 5, 3, 1]
# After Sort v2 [1, 3, 5, 6, 9]
# clrs time 0.8316874589945655
# swap time 1.358511415994144
# clrs time 2.743471750000026
# swap time 5.137141999992309