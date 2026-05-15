nums = sorted(list(map(int,input().split())))
len_n = len(nums)
result = set()

for ind in range(len_n - 2):
  left = ind + 1
  right = len_n - 1
  
  while left < right:
    if nums[ind] + nums[left] + nums[right] < 0:
      left += 1
    elif nums[ind] + nums[left] + nums[right] > 0:
      right -= 1
    else: 
      result.add((nums[ind], nums[left], nums[right]))
      left += 1
      right -= 1

print([list(n) for n in result])
