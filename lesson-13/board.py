# LRU-cache


class LRUCache:

    def __init__(self, limit=42):
        if limit <= 0:
            raise ValueError("Error limit can't be less 0")

        self.limit = limit
        self.cache = {}

    def get(self, key):
        if key not in self.cache:
            return None

        value = self.cache.pop(key)
        self.cache[key] = value

        return value

    def set(self, key, value):
        if key in self.cache:
            value = self.cache.pop(key)

        self.cache[key] = value

        if len(self.cache) > self.limit:
            first = next(iter(self.cache))
            self.cache.pop(first)


cache = LRUCache(2)

cache.set("k1", "val1")
cache.set("k2", "val2")

assert cache.get("k3") is None
assert cache.get("k2") == "val2"
assert cache.get("k1") == "val1"

cache.set("k3", "val3")

assert cache.get("k3") == "val3"
assert cache.get("k2") is None
assert cache.get("k1") == "val1"


######################
# Node(1) -> Node(2) -> Node(3) -> None


class Node:
    next: Node
    val: Any


def reverse_list(node: Node) -> Node:
    # time: O(n)
    # mem: O(1)

    curr = node
    prev = None

    while curr:
        nxt = curr.next
        curr.next = prev

        prev = curr
        curr = nxt

    return prev


# [1, 2, 3, 1, 5, 2, 9], k = 8, res = (3, 5)

def two_sum(nums, k):
    # time: O(n)
    # mem: O(n)

    passed = set()
    for num in nums:
        minus = k - num
        if minus in passed:
            return minus, num
        passed.add(num)

    return None


#########################
[1, 2, 3, 3, 4], [1, 2, 5, 6] -> [1, 1, 2, 2, 3, 3, 4, 5, 6]
# n m

def merge_lists(list1, list2):
    # time: O(n+m)
    # mem: O(1)

    point1 = 0
    point2 = 0
    result = []

    while point1 < len(list1) and point2 < len(list2):

        if list1[point1] < list2[point2]:
            result.append(list1[point1])
            point1 += 1
        else:
            result.append(list2[point2])
            point2 += 1

    if point2 < len(list2):
        for i in range(point2, len(list2)):
            result.append(list2[i])

    if point1 < len(list1):
        result.extend(list1[i] for i in range(point1, len(list1)))

    return result
