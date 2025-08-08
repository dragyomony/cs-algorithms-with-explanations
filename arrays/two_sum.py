def two_sum(nums, target):
    seen = {}
    for i, x in enumerate(nums):
        if target - x in seen:
            return [seen[target - x], i]
        seen[x] = i
    return None

def _self_test():
    assert two_sum([2,7,11,15], 9) == [0,1]
if __name__ == "__main__":
    _self_test()
