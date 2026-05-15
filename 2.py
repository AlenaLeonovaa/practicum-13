students = int(input())
common = set(input().split())
for student in range(students - 1):
  list_n = set(input().split())
  common &= list_n

print(len(common))
  