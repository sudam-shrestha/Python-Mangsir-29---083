def add(*nums):
    # return sum(nums)
    total = 0
    for n in nums:
        total+=n
    return total


def sub(*nums):
    # return sub(nums)
    total = 0
    for n in nums:
        total-=n
    return total


def mul(*nums):
    # return mul(nums)
    total = 1
    for n in nums:
        total*=n
    return total