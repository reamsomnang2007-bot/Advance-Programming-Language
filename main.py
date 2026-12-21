nums = [4, 6, 7, 8, 9, 0, 21, 23, 56]
target = 10
def search_item(list, target):
    for i in range(len(list)):
        if nums[i] == target:
            return i
    return None

def find_index(index):
    if index == None:
        print(f"{target} not found!")
    else:
        print(f"{target} is found at index {index}")


found_index = search_item(nums, target)
find_index(found_index)

