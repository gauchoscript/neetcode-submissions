from typing import List


def find_max_in_each_list(nested_arr: List[List[int]]) -> List[int]:
    max_list = [float("-inf")] * len(nested_arr)

    for i, nested in enumerate(nested_arr):
        for n in nested:
            if n > max_list[i]:
                max_list[i] = n
    
    return max_list


# do not modify below this line
print(find_max_in_each_list([[1, 2], [3, 4, 2]]))
print(find_max_in_each_list([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
print(find_max_in_each_list([[5, 6, 2, 8], [9], [9, 10], [11, 10, 11]]))
print(find_max_in_each_list([[10, 2, 3], [5, 1, 4], [2, 3]]))
