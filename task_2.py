## Find the Second Largest Number in a List
def second_largest(nums):
    # remove duplicates
    unique_num = list(set(nums))
    # sort biggest → smallest
    unique_num.sort(reverse=True)
    return unique_num[1]

print(second_largest([10, 25, 20, 8]))