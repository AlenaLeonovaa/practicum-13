str1 = input()
str2 = input()
value = input()

common = set(str1.split()) & set(str2.split())
if value in common:
  print('yes')
else:
  print('no')
  