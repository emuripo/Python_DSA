#Brute Force Solution
# def pair_with_target_sum(numbers, target):
#     result = []
#     for i in range(len(numbers)):
#         for j in range(i + 1, len(numbers)):
#             add = numbers[i] + numbers[j]
#             if add == target:
#                 result.append([i, j])   # <- una sola lista [i, j], con los ÍNDICES (no los valores)
#     return result gh 