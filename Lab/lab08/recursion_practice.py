"""Recursion Practice (No solutions included)

用法：
1) 直接在每个函数里实现递归逻辑（不要改函数名和参数）。
2) 可以用 doctest 自测：
   python3 -m doctest -v recursion_practice.py
3) 写完后发我，我给你逐题判思路与边界条件。
"""


class Tree:
    """Simple Tree ADT for practice.

    >>> t = Tree(1, [Tree(2), Tree(3, [Tree(4)])])
    >>> t.label
    1
    >>> [b.label for b in t.branches]
    [2, 3]
    >>> t.branches[1].branches[0].label
    4
    """

    def __init__(self, label, branches=None):
        self.label = label
        self.branches = list(branches) if branches else []
        for b in self.branches:
            assert isinstance(b, Tree)

    def is_leaf(self):
        return not self.branches

    def __repr__(self):
        if self.branches:
            return f"Tree({self.label}, {self.branches})"
        return f"Tree({self.label})"


# =====================
# A. 线性递归（2题）
# =====================

def count_odd(nums):
    """Return how many odd numbers are in nums.

    约束：请用递归，不要用循环。

    >>> count_odd([])
    0
    >>> count_odd([2, 4, 6])
    0
    >>> count_odd([1, 2, 3, 4, 5])
    3
    """
    raise NotImplementedError


def is_palindrome(s):
    """Return whether string s is a palindrome.

    约束：请用递归，不要用循环。

    >>> is_palindrome("")
    True
    >>> is_palindrome("a")
    True
    >>> is_palindrome("abba")
    True
    >>> is_palindrome("abc")
    False
    """
    raise NotImplementedError


# =====================
# B. 树递归（2题）
# =====================

def tree_height(t):
    """Return the height of tree t.

    定义：叶子高度为 0；根到最深叶子的边数。

    >>> tree_height(Tree(10))
    0
    >>> tree_height(Tree(1, [Tree(2), Tree(3)]))
    1
    >>> tree_height(Tree(1, [Tree(2, [Tree(5)]), Tree(3)]))
    2
    """
    raise NotImplementedError


def contains_value(t, x):
    """Return whether x appears anywhere in tree t.

    >>> t = Tree(1, [Tree(2), Tree(3, [Tree(4), Tree(5)])])
    >>> contains_value(t, 5)
    True
    >>> contains_value(t, 6)
    False
    """
    raise NotImplementedError


# =====================
# C. 回溯递归（2题）
# =====================

def all_subsets(nums):
    """Return all subsets of nums.

    要求：
    - 返回值是“列表的列表”，顺序不限。
    - 每个元素最多使用一次（按位置选/不选）。

    >>> result = all_subsets([1, 2])
    >>> sorted(result)
    [[], [1], [1, 2], [2]]
    >>> len(all_subsets([1, 2, 3]))
    8
    """
    raise NotImplementedError


def can_make_sum(nums, target):
    """Return whether some subset of nums can sum to target.

    约束：请用回溯递归（选/不选当前元素）。

    >>> can_make_sum([3, 34, 4, 12, 5, 2], 9)
    True
    >>> can_make_sum([3, 34, 4, 12, 5, 2], 30)
    False
    >>> can_make_sum([], 0)
    True
    """
    raise NotImplementedError


# =====================
# D. 分治递归（2题）
# =====================

def binary_search(nums, target):
    """Return index of target in sorted nums, else -1.

    约束：
    - 必须递归实现
    - nums 已升序

    >>> binary_search([], 1)
    -1
    >>> binary_search([1, 3, 5, 7, 9], 1)
    0
    >>> binary_search([1, 3, 5, 7, 9], 7)
    3
    >>> binary_search([1, 3, 5, 7, 9], 4)
    -1
    """
    raise NotImplementedError


def merge_sorted(left, right):
    """Merge two sorted lists and return a new sorted list.

    约束：请用递归，不要用循环。

    >>> merge_sorted([], [])
    []
    >>> merge_sorted([1, 4, 8], [])
    [1, 4, 8]
    >>> merge_sorted([], [2, 3])
    [2, 3]
    >>> merge_sorted([1, 4, 8], [2, 3, 10])
    [1, 2, 3, 4, 8, 10]
    """
    raise NotImplementedError


# 可选加练（同样别看答案，自己加函数实现）
# 1) reverse_string(s)
# 2) tree_sum(t)
# 3) generate_parentheses(n)
# 4) merge_sort(nums)
