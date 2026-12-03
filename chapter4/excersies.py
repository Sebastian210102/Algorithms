'''
4.1 Write out the code for the earlier sum function.
4.2 Write a recursive function to count the number of items in a
list.
4.3 Write a recursive function to find the maximum number in a
list.
4.4 Remember binary search from chapter 1? It’s a D&C algorithm,
too. Can you come up with the base case and recursive case for
binary search
'''

# 4.1

lista = [1,2,6,8]

def sum_recursiva(lista: list):

    if not lista:
        return 0 
    
    return lista[0] + sum_recursiva(lista[1::])

print(sum_recursiva(lista))

lista = []
print(sum_recursiva(lista))



#4.2

def count_recursiva(lista: list):
    if not lista:
        return 0

    return 1 + count_recursiva(lista[1::])


print(F'Total de elementos {count_recursiva(lista)}')

lista = [1,2,6,8]
print(F'Total de elementos {count_recursiva(lista)}')



lista = [1,2,45,6,8,10,6]

def max_num(lista: list):
    
    if len(lista) == 2:
        
        return lista[0] if lista[0] > lista[1] else lista[1]

    sub_max = max_num(lista[1::])

    return lista[0] if lista[0] > sub_max else sub_max

print(max_num(lista))