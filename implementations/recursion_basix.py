# 1
# countdown(3) prints 3, 2, 1
# def countdown(x: int):
#     print(x)    
#     if x == 1:
#         return 
#     return countdown(x - 1)
# countdown(3)

# 2
# count_up(3) prints 1, 2, 3 (still only takes n)
# def count_up(x):
#     if x == 0:
#         return
#     count_up(x - 1)
#     print(x)
# count_up(3)

# 3
# sum_to(4) → 10
# def sum_to(x):
#     if x == 0:
#         return 0
#     return x + sum_to(x - 1)

# 4
# power(2, 5) → 32
# def power(x, n):
#     if n == 0:
#         return 1
#     if n == 1: 
#         return x
#     return x * power(x, n - 1)

# 5 
# sum_list([3, 1, 4]) → 8
# def sum_list(ls: list) -> int:
#     index = len(ls) - 1       
#     if len(ls) == 0:
#         return 0
#     return  ls[-1] + sum_list(ls[0:index])

# 6
# max_list([3, 9, 2]) → 9
# def max_list(ls: list) -> int:
#     index = len(ls) - 1
#     if len(ls) == 0:
#         return None
#     if index == 0:
#         return ls[index]
#     maximum =  max_list(ls[0:index])
#     if ls[-1] > maximum:
#         maximum = ls[-1]
#     return maximum


# 7
# reverse_string("cat") → "tac"
# def reverse_string(x):
#     index = len(x) - 1
#     if len(x) == 0:
#         return ""
#     return x[-1] + reverse_string(x[0:index])


# 8
# fib(7) → 13, where fib(0) = 0 and fib(1) = 1
# def fib(x):
#     if x == 0:
#         return 0
#     if x == 1:
#         return 1
#     return fib(x - 1) + fib(x - 2)


# 9
# sum_tree(root) → 415
# def sum_tree(root):
#     sum_of_tree = 0
#     if root is None:
#         return sum_of_tree

#     if root is not None:
#         sum_of_tree += root.value

#     return root.value + sum_tree(root.left) + sum_tree(root.right)

# 10
# count_leaves(root) → 4
# def count_leaves(root):
#     count = 0
#     if root is None:
#         return count

#     if root.left is None and root.right is None:
#         count += 1

#     return count + count_leaves(root.left) + count_leaves(root.right)
