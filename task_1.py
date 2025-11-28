# task : Flatten a Nested List



def flatten_list(lst):
    result = []
    for item in lst:
        if isinstance(item , list):
            result.extend(flatten_list(item))
        else:
            result.append(item)

    return result

print(flatten_list([1,  [[52]], [2, 3], [4, [5]]]))