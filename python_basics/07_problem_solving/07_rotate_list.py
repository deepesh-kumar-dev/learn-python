# Slicing [k:] + [:k]

def rotate_left(nums: list[int], k: int) -> list[int]:
    if not nums:
        return []
    k = k % len(nums)
    return nums[k:] + nums[:k]

def rotate_right(nums: list[int], k: int) -> list[int]:
    if not nums:
        return []
    k = k % len(nums)
    return nums[len(nums) - k:] + nums[: len(nums) - k]

if __name__ == "__main__":
    data = [1, 2, 3, 4, 5]
    print(rotate_left(data, 2))    # [3, 4, 5, 1, 2]
    print(rotate_right(data, 2))   # [4, 5, 1, 2, 3]