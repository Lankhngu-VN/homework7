def findmajority(nums):
    count = 0
    candidate = None
    for x in nums:
        if count ==0:
            candidate = x
        count += 1 if x == candidate else -1
    if nums.count(candidate) > len(nums) / 2:
        print(candidate)
nums = list(map(int, input().split()))
findmajority(nums)