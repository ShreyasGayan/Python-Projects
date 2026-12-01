def sumList(nums):
    sum = 0
    val = 0
    new_list = []
    for i in nums:
        sum+=nums[val]
        val += 1
        new_list.append(sum)
    return new_list


nums = [1,2,3,4,5]
print(sumList(nums))
