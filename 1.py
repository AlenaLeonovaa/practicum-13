numbers = list(map(int,input().split()))
target = int(input())
seen = set()
duplicates = set()

for num in numbers:
  if num in seen:
    duplicates.add(num)
  seen.add(num)
  
if target in duplicates:
  print('yes')
else:
  print('no')
  