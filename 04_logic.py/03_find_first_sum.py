"""
Dado un array de números y un número goal, encuentra los dos primeros números del array que sumen el número goal y devuelve sus índices. Si no existe tal combinación, devuelve None.

nums = [4, 5, 6, 2]
goal = 8

find_first_sum(nums, goal)  # [2, 3]
"""

import os   
os.system("clear")

nums = [4, 5, 6, 2]
goal = 8

# def find_first_num(nums,goal):
#     for i in range(len(nums)):
#         for j in range(i + 1, len(nums)):
#             if nums[i] + nums[j] == goal:
#                 return [i, j]
    
#     return None

# print(find_first_num(nums, goal))


#Con diccionarios 

def find_firt_num_dict(nums, goal):
    seen = {} #Diccionario para guardar el numero y su indice

    for index, num in enumerate(nums):
        missing = goal - num #Numero que nos falta para la meta
        if missing in seen: 
            return [seen[missing], index]
        
        seen[num] = index #Guardar el numero actual a los vistos, porque no hemos encontrado el numero que falta

    return None


print(find_firt_num_dict(nums, goal))
    