sladkoejkin = set(input().split())
N = int(input())
for _ in range(N):
  list_N = set(input().split())
  sladkoejkin -= list_N
  
print(len(sladkoejkin))
