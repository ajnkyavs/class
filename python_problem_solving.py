

# 1. Find the second-largest unique element without sort() or max()

def second_largest(arr):
    largest = None
    second = None

    for num in arr:
        if largest is None or num > largest:
            if num != largest:
                second = largest
            largest = num
        elif num != largest and (second is None or num > second):
            second = num

    return second



# 2. Find all pairs whose sum equals the target

def find_pairs(arr, target):
    seen = set()
    pairs = set()

    for num in arr:
        needed = target - num
        if needed in seen:
            pairs.add((min(num, needed), max(num, needed)))
        seen.add(num)

    return list(pairs)



# 3. Move all zeros to the end, keeping the order

def move_zeros(arr):
    result = []

    for num in arr:
        if num != 0:
            result.append(num)

    zero_count = len(arr) - len(result)
    result.extend([0] * zero_count)

    return result




# 4. Find the missing number from 1 to N

def missing_number(arr, n):
    expected_sum = n * (n + 1) // 2
    actual_sum = sum(arr)

    return expected_sum - actual_sum



# 5. Find duplicate elements without nested loops

def find_duplicates(arr):
    seen = set()
    duplicates = set()

    for num in arr:
        if num in seen:
            duplicates.add(num)
        else:
            seen.add(num)

    return list(duplicates)



# 6. Find the first non-repeating character

def first_non_repeating(text):
    count = {}

    for char in text:
        count[char] = count.get(char, 0) + 1

    for char in text:
        if count[char] == 1:
            return char

    return None




# 7. Check whether two strings are anagrams without sorted()

def are_anagrams(first, second):
    if len(first) != len(second):
        return False

    count = {}

    for char in first:
        count[char] = count.get(char, 0) + 1

    for char in second:
        if char not in count:
            return False

        count[char] -= 1

        if count[char] < 0:
            return False

    return True



# 8. Merge two sorted arrays without sort()

def merge_sorted_arrays(first, second):
    i = 0
    j = 0
    result = []

    while i < len(first) and j < len(second):
        if first[i] <= second[j]:
            result.append(first[i])
            i += 1
        else:
            result.append(second[j])
            j += 1

    while i < len(first):
        result.append(first[i])
        i += 1

    while j < len(second):
        result.append(second[j])
        j += 1

    return result



# 9. Rotate an array to the right by K positions

def rotate_right(arr, k):
    if not arr:
        return []

    k = k % len(arr)
    return arr[-k:] + arr[:-k] if k else arr[:]



# 10. Find intersection, including duplicate occurrences

def intersection_with_duplicates(first, second):
    counts = {}

    for num in first:
        counts[num] = counts.get(num, 0) + 1

    result = []

    for num in second:
        if counts.get(num, 0) > 0:
            result.append(num)
            counts[num] -= 1

    return result




# 11. Maximum sum of a contiguous subarray

def max_subarray_sum(arr):
    if not arr:
        return 0

    current_sum = arr[0]
    best_sum = arr[0]

    for num in arr[1:]:
        current_sum = max(num, current_sum + num)
        best_sum = max(best_sum, current_sum)

    return best_sum



# 12. Longest substring without repeating characters

def longest_unique_substring(text):
    last_seen = {}
    start = 0
    best_length = 0

    for end in range(len(text)):
        char = text[end]

        if char in last_seen and last_seen[char] >= start:
            start = last_seen[char] + 1

        last_seen[char] = end
        best_length = max(best_length, end - start + 1)

    return best_length



# 13. Longest common prefix

def longest_common_prefix(words):
    if not words:
        return ""

    prefix = words[0]

    for word in words[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]

            if prefix == "":
                return ""

    return prefix



# 14. Group strings into anagram groups

def group_anagrams(words):
    groups = {}

    for word in words:
        key = tuple(sorted(word))
        groups.setdefault(key, []).append(word)

    return list(groups.values())



# 15. Find the Kth largest element in an unsorted array

def kth_largest(arr, k):
    if k < 1 or k > len(arr):
        return None

    values = arr[:]

    for i in range(k):
        largest_index = i

        for j in range(i + 1, len(values)):
            if values[j] > values[largest_index]:
                largest_index = j

        values[i], values[largest_index] = values[largest_index], values[i]

    return values[k - 1]




# 16. Check balanced parentheses using a stack

def balanced_parentheses(text):
    stack = []
    pairs = {')': '(', ']': '[', '}': '{'}

    for char in text:
        if char in "([{":
            stack.append(char)
        elif char in ")]}":
            if not stack or stack.pop() != pairs[char]:
                return False

    return len(stack) == 0



# 17. Find all subarrays whose sum equals target

def subarrays_with_sum(arr, target):
    result = []
    prefix_sums = {0: [-1]}
    current_sum = 0

    for i, num in enumerate(arr):
        current_sum += num
        needed = current_sum - target

        if needed in prefix_sums:
            for start_index in prefix_sums[needed]:
                result.append(arr[start_index + 1:i + 1])

        prefix_sums.setdefault(current_sum, []).append(i)

    return result



# 18. Merge overlapping intervals

def merge_intervals(intervals):
    if not intervals:
        return []

    intervals = sorted(intervals, key=lambda item: item[0])
    merged = [intervals[0][:]]

    for start, end in intervals[1:]:
        last = merged[-1]

        if start <= last[1]:
            last[1] = max(last[1], end)
        else:
            merged.append([start, end])

    return merged




# 19. Search in a rotated sorted array

def search_rotated(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid

        if arr[left] <= arr[mid]:
            if arr[left] <= target < arr[mid]:
                right = mid - 1
            else:
                left = mid + 1
        else:
            if arr[mid] < target <= arr[right]:
                left = mid + 1
            else:
                right = mid - 1

    return -1



# 20. Longest consecutive sequence

def longest_consecutive(arr):
    numbers = set(arr)
    best_length = 0

    for num in numbers:
        if num - 1 not in numbers:
            current = num
            length = 1

            while current + 1 in numbers:
                current += 1
                length += 1

            best_length = max(best_length, length)

    return best_length



# 21. Trapping rainwater

def trapped_rainwater(height):
    left = 0
    right = len(height) - 1
    left_max = 0
    right_max = 0
    water = 0

    while left < right:
        if height[left] < height[right]:
            left_max = max(left_max, height[left])
            water += left_max - height[left]
            left += 1
        else:
            right_max = max(right_max, height[right])
            water += right_max - height[right]
            right -= 1

    return water




# 22. Median of two sorted arrays in O(log(min(m, n)))

def median_two_sorted(first, second):
    if len(first) > len(second):
        first, second = second, first

    m = len(first)
    n = len(second)
    left_size = (m + n + 1) // 2
    low = 0
    high = m

    while low <= high:
        i = (low + high) // 2
        j = left_size - i

        left_a = float("-inf") if i == 0 else first[i - 1]
        right_a = float("inf") if i == m else first[i]
        left_b = float("-inf") if j == 0 else second[j - 1]
        right_b = float("inf") if j == n else second[j]

        if left_a <= right_b and left_b <= right_a:
            if (m + n) % 2:
                return max(left_a, left_b)

            return (max(left_a, left_b) + min(right_a, right_b)) / 2

        if left_a > right_b:
            high = i - 1
        else:
            low = i + 1

    return None



# 23. Maximum product of a contiguous subarray

def max_product_subarray(arr):
    if not arr:
        return 0

    max_product = arr[0]
    min_product = arr[0]
    answer = arr[0]

    for num in arr[1:]:
        if num < 0:
            max_product, min_product = min_product, max_product

        max_product = max(num, max_product * num)
        min_product = min(num, min_product * num)
        answer = max(answer, max_product)

    return answer



# 24. Smallest missing positive integer

def first_missing_positive(arr):
    numbers = set(arr)
    answer = 1

    while answer in numbers:
        answer += 1

    return answer



# 25. Count subarrays whose sum equals K

def count_subarrays_sum_k(arr, k):
    counts = {0: 1}
    current_sum = 0
    total = 0

    for num in arr:
        current_sum += num
        total += counts.get(current_sum - k, 0)
        counts[current_sum] = counts.get(current_sum, 0) + 1

    return total




# 26. Longest increasing subsequence

def longest_increasing_subsequence(arr):
    if not arr:
        return []

    dp = [1] * len(arr)
    previous = [-1] * len(arr)

    for i in range(len(arr)):
        for j in range(i):
            if arr[j] < arr[i] and dp[j] + 1 > dp[i]:
                dp[i] = dp[j] + 1
                previous[i] = j

    best_index = dp.index(max(dp))
    result = []

    while best_index != -1:
        result.append(arr[best_index])
        best_index = previous[best_index]

    return result[::-1]



# 27. Coin Change using dynamic programming

def coin_change(coins, amount):
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0

    for value in range(1, amount + 1):
        for coin in coins:
            if coin <= value:
                dp[value] = min(dp[value], dp[value - coin] + 1)

    if dp[amount] == float("inf"):
        return -1

    return dp[amount]



# 28. Word Break using dynamic programming

def word_break(text, word_list):
    words = set(word_list)
    dp = [False] * (len(text) + 1)
    dp[0] = True

    for i in range(1, len(text) + 1):
        for j in range(i):
            if dp[j] and text[j:i] in words:
                dp[i] = True
                break

    return dp[len(text)]




# 29. Minimum jumps to reach the last index

def min_jumps(arr):
    n = len(arr)

    if n <= 1:
        return 0

    jumps = 0
    current_end = 0
    farthest = 0

    for i in range(n - 1):
        if i > farthest:
            return -1

        farthest = max(farthest, i + arr[i])

        if i == current_end:
            if farthest == current_end:
                return -1

            jumps += 1
            current_end = farthest

            if current_end >= n - 1:
                return jumps

    return -1



# 30. Maximum stock profit with multiple transactions

def max_stock_profit(prices):
    profit = 0

    for i in range(1, len(prices)):
        if prices[i] > prices[i - 1]:
            profit += prices[i] - prices[i - 1]

    return profit



# 31. LRU Cache with O(1) get() and put()

class LRUCache:
    def __init__(self, capacity):
        from collections import OrderedDict
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            return -1

        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        if self.capacity <= 0:
            return

        if key in self.cache:
            self.cache.move_to_end(key)

        self.cache[key] = value

        if len(self.cache) > self.capacity:
            self.cache.popitem(last=False)




# 32. Min Stack with O(1) operations

class MinStack:
    def __init__(self):
        self.stack = []
        self.minimum_stack = []

    def push(self, value):
        self.stack.append(value)

        if not self.minimum_stack or value <= self.minimum_stack[-1]:
            self.minimum_stack.append(value)

    def pop(self):
        if not self.stack:
            return None

        value = self.stack.pop()

        if value == self.minimum_stack[-1]:
            self.minimum_stack.pop()

        return value

    def top(self):
        if not self.stack:
            return None

        return self.stack[-1]

    def getMin(self):
        if not self.minimum_stack:
            return None

        return self.minimum_stack[-1]



# 33. Number of islands using DFS

def number_of_islands(grid):
    if not grid:
        return 0

    rows = len(grid)
    cols = len(grid[0])
    visited = set()

    def dfs(r, c):
        if (r < 0 or r >= rows or c < 0 or c >= cols
                or grid[r][c] != "1" or (r, c) in visited):
            return

        visited.add((r, c))
        dfs(r + 1, c)
        dfs(r - 1, c)
        dfs(r, c + 1)
        dfs(r, c - 1)

    islands = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r, c) not in visited:
                dfs(r, c)
                islands += 1

    return islands




# 34. Dijkstra's shortest path algorithm

def dijkstra(graph, start):
    import heapq

    distances = {node: float("inf") for node in graph}
    distances[start] = 0
    heap = [(0, start)]

    while heap:
        distance, node = heapq.heappop(heap)

        if distance > distances[node]:
            continue

        for neighbor, weight in graph[node]:
            new_distance = distance + weight

            if new_distance < distances.get(neighbor, float("inf")):
                distances[neighbor] = new_distance
                heapq.heappush(heap, (new_distance, neighbor))

    return distances



# 35. Detect a cycle in directed and undirected graphs

def has_cycle_undirected(graph):
    visited = set()

    def dfs(node, parent):
        visited.add(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                if dfs(neighbor, node):
                    return True
            elif neighbor != parent:
                return True

        return False

    for node in graph:
        if node not in visited:
            if dfs(node, None):
                return True

    return False


def has_cycle_directed(graph):
    visited = set()
    active = set()

    def dfs(node):
        visited.add(node)
        active.add(node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                if dfs(neighbor):
                    return True
            elif neighbor in active:
                return True

        active.remove(node)
        return False

    for node in graph:
        if node not in visited:
            if dfs(node):
                return True

    return False



# 36. Topological sorting using DFS

def topological_sort(graph):
    visited = set()
    active = set()
    result = []

    def dfs(node):
        if node in active:
            raise ValueError("Graph contains a cycle")

        if node in visited:
            return

        visited.add(node)
        active.add(node)

        for neighbor in graph[node]:
            dfs(neighbor)

        active.remove(node)
        result.append(node)

    for node in graph:
        if node not in visited:
            dfs(node)

    return result[::-1]




# 37. N-Queens problem using backtracking

def solve_n_queens(n):
    solutions = []
    board = [["." for _ in range(n)] for _ in range(n)]
    columns = set()
    diagonals1 = set()
    diagonals2 = set()

    def backtrack(row):
        if row == n:
            solutions.append(["".join(line) for line in board])
            return

        for col in range(n):
            diagonal1 = row - col
            diagonal2 = row + col

            if (col in columns or diagonal1 in diagonals1
                    or diagonal2 in diagonals2):
                continue

            board[row][col] = "Q"
            columns.add(col)
            diagonals1.add(diagonal1)
            diagonals2.add(diagonal2)

            backtrack(row + 1)

            board[row][col] = "."
            columns.remove(col)
            diagonals1.remove(diagonal1)
            diagonals2.remove(diagonal2)

    backtrack(0)
    return solutions



# 38. Generate permutations without duplicates

def unique_permutations(items):
    items = list(items)
    result = []
    used = [False] * len(items)
    current = []

    def backtrack():
        if len(current) == len(items):
            result.append(current[:])
            return

        for i in range(len(items)):
            if used[i]:
                continue

            if i > 0 and items[i] == items[i - 1] and not used[i - 1]:
                continue

            used[i] = True
            current.append(items[i])

            backtrack()

            current.pop()
            used[i] = False

    items.sort()
    backtrack()
    return result




# 39. Serialize and deserialize a binary tree

class TreeNode:
    def __init__(self, value):
        self.val = value
        self.left = None
        self.right = None


def serialize(root):
    values = []

    def preorder(node):
        if node is None:
            values.append("#")
            return

        values.append(str(node.val))
        preorder(node.left)
        preorder(node.right)

    preorder(root)
    return ",".join(values)


def deserialize(data):
    values = iter(data.split(","))

    def build_tree():
        value = next(values)

        if value == "#":
            return None

        node = TreeNode(int(value))
        node.left = build_tree()
        node.right = build_tree()
        return node

    return build_tree()



# 40. Lowest common ancestor in a binary tree

def lowest_common_ancestor(root, p, q):
    if root is None or root is p or root is q:
        return root

    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)

    if left is not None and right is not None:
        return root

    return left if left is not None else right
