arr = [-200, 500, 300, -900, 400, 700, -100, 600]

current_sum = arr[0]
max_sum =arr[0]

for i in range(1, len(arr)):
    current_sum = max(arr[i], current_sum + arr[i])
    max_sum = max(max_sum, current_sum)

print("highest total profit:", max_sum)