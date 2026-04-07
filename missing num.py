def find_missing(nums):
    n = len(nums) + 1
    expected_sum = n * (n+1) // 2
    return  expected_sum - sum(nums)


print(find_missing([1,2,3,4,6]))
print(find_missing([1,3,4,5]))
print(find_missing([1,3]))


'''
O/P

5
2
2

'''