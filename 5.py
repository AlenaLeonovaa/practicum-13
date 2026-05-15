number = int(input())
set_num = set(n for n in range(2, number+1))
for num in range(2, int(number ** 0.5)+1):
  if num in set_num:
    multiples = set(n for n in range(num * num, number + 1, num))
    set_num -= multiples
    
print(set_num)
