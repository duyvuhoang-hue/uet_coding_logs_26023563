nums = list(map(int, input().split()))
nums.sort()
ans = nums[0]
max_count = 0
for x in nums:
  if nums.count(x) > max_count:
    max_count = nums.count(x)
    ans = x
print(ans)