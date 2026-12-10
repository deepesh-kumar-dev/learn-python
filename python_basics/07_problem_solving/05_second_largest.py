# Single pass, edge cases (duplicates, short list)

def second_largest(nums: list[int]) -> int | None:
    nums = list(set(nums))
    if len(nums) < 2:
        return None
    nums.sort()
    return nums[-2]

if __name__ == "__main__":
    print(second_largest([10, 5, 8, 20, 3]))