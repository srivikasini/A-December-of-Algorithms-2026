n = int(input())
arr = input().split()

arr.sort(key=lambda x: len(x))

print(" ".join(arr))
