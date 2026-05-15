from itertools import combinations
numbers = set(map(int, input().split()))
result = []

for num in range(len(numbers) +1):
  for subset in combinations(numbers, num):
    result.append(subset)

print(result)
