import time
import matplotlib.pyplot as plt
def binary_search(arr,key):
    low,high=0,len(arr)-1
    while(low<=high):
        mid = (low+high)//2
        if arr[mid]==key:
            return mid
        elif key<arr[mid]:
            high = mid-1
        else :
            low=mid+1
    return -1
pages = [11,34,58,123,148,167,196,245,299]
key=148
search_start_time = time.time()
result=binary_search(pages,key)
search_end_time = time.time()
search_time = search_end_time - search_start_time
print(f"Search time: {search_time} seconds")
if result!=-1:
    print(f"page {key} : index {result}")
else:
    print("Page not found")
def linear_search(arr, key):
    for i in range(len(arr)):
        if arr[i] == key:
            return i
    return -1
start_time = time.time()
result = linear_search(pages, key)
end_time = time.time()
linear_search_time = end_time - start_time
print(f"Linear search time: {linear_search_time} seconds")
if result != -1:
    print(f"page {key} : index {result}")
else:
    print("Page not found")
sizes = [10, 100, 1000, 5000, 10000]
linear_times = []
binary_times = []
for size in sizes:
    arr = list(range(size))
    key = size - 1  

    start_time = time.time()
    linear_search(arr, key)
    end_time = time.time()
    linear_times.append(end_time - start_time)

    start_time = time.time()
    binary_search(arr, key)
    end_time = time.time()
    binary_times.append(end_time - start_time)
plt.plot(sizes, linear_times, label='Linear Search', )
plt.plot(sizes, binary_times, label='Binary Search',)
plt.xlabel('Array Size')
plt.ylabel('Time (seconds)')
plt.title('Search Algorithm Time Complexity')
plt.legend()
plt.show()