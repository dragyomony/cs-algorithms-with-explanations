# Two Sum

Use a hash map to track numbers we have seen. For each x, check if target minus x is in the map. If yes, return the pair.

- Time O(n)
- Space O(n)

Example
nums 2 7 11 15, target 9. We see 2 then 7. 9 minus 7 is 2 which we have in the map so return indices 0 and 1.
