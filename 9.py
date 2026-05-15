from itertools import combinations
numbers = set(map(int, input().split()))
K = int(input())
result = []

for subset in combinations(numbers, K):
  result.append(subset)
print(result)
