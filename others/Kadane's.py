# Te dan un array de enteros nums que puede tener negativos. 
# Tenés que encontrar el subarray contiguo (elementos consecutivos, no podés saltar) 
# cuya suma sea la máxima posible, 
# y devolver esa suma.

def max_subarray(nums):
    pass

casos = [
    ([-2, 1, -3, 4, -1, 2, 1, -5, 4], 6),   # del enunciado (mezclado)
    ([1], 1),                                # caso mínimo: un solo elemento
    ([1, 2, 3, 4], 10),                      # todo positivo: sumás todo
    ([-1, -2, -3, -4], -1),                  # todo negativo: el menos malo
    ([3, 2, -6, 4, 3], 7),                   # contraejemplo: sumar all da 6, pero [4,3] da 7
]

for i, (entrada, esperado) in enumerate(casos):
    resultado = max_subarray(entrada)
    estado = "success" if resultado == esperado else "x"
    print(f"{estado} caso{i}: max_subarray")
