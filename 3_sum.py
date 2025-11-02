def threeSum(nums):
	nums.sort()
	left = 0
	right = 0
	d = {}
	print(d, nums, list(range(len(nums))))
	t = []
	for i in range(len(nums)):
		left = i+1
		right = len(nums) - 1
		while left < right:
			if nums[i] + nums[left] + nums[right] == 0:
				if i != left != right:
					t.append([nums[i], nums[left], nums[right]])
					break
				else:
					if nums[i] + nums[left+1] + nums[right] > 0:
						right -= 1
					else:
						left += 1
			elif nums[i] + nums[left] + nums[right] > 0:
				right -= 1
			elif nums[i] + nums[left] + nums[right] < 0:
				left += 1
	return t

nums = [-1,0,1,2,-1,-4]
print(threeSum(nums))