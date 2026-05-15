from itertools import permutations
numbers = set(map(int, input().split()))
list_sort = sorted(numbers)
print(list_sort)

for perm in permutations(list_sort):
  print(perm)
  