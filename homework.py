import time
import Coverage.py
start = time.time()
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    midl = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    return quick_sort(left) + midl + quick_sort(right)
arry = [10,3,5,2,56,8,45,86,3]

sorted_lst = quick_sort(arry)

print(f'un sorted - {arry}\n'
       f'sorted List {sorted_lst}')
end = time.time()
print(f"Время выполнения: {end - start} секунд") # 5.2928924560546875e-05 секунд
starting = time.time()
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left,right)
def merge(left,right):
    sorted_lst = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            sorted_lst.append(left[i])
            i += 1
        else:
            sorted_lst.append(right[j])
            j += 1
    sorted_lst.extend(left[i:])
    sorted_lst.extend(right[j:])
    return sorted_lst
arry = [10,3,5,2,56,8,45,86,3]
sorted_lst = merge_sort(arry)
print(f'un sorted - {arry}\n'
      f'sorted List {sorted_lst}')
ending = time.time()
print(f"Время выполнения: {ending - starting} секунд") # 3.314018249511719e-05 секунд

