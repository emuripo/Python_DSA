# Te dan un array prices donde prices[i] es el precio de una acción en el día i. 
# Querés comprar un día y vender un día posterior para sacar la máxima ganancia. 
# Devolvés esa ganancia máxima. Si no hay forma de ganar (los precios solo bajan), 
# devolvés 0.
#La restricción clave: comprás antes de vender. No podés vender en el día 2 y comprar en el día 5 — el tiempo va hacia adelante. Eso es lo que hace el problema interesante.

def max_profit(prices):
    max_ganancia = 0
    
    for i in range(len(prices)):
        for j in range(i + 1, len(prices)):
            ganancia = prices[j] - prices[i]
            if ganancia > max_ganancia:
                max_ganancia = ganancia
    return max_ganancia            
    
   
    
    



edgeCases = [
    ([7, 1, 5, 3, 6, 4], 5),  # caso base: compra en 1, vende en 6
    ([7, 6, 4, 3, 1], 0),  # solo baja: nunca conviene vender -> 0
    ([1, 2, 3, 4, 5], 4),  # solo sube: compra en 1, vende en 5
    ([2, 4, 1], 2),  # el max (4) viene ANTES del min (1): tumba soluciones ingenuas
    ([3, 3, 3], 0),  # precio constante toda la serie -> 0
    ([1], 0),  # un solo día: no podés vender -> 0
    ([2, 1], 0),  # baja: mejor no operar
    ([0, 5], 5),  # precio puede ser 0: compra en 0, vende en 5
    ([2, 0, 3], 3),  # 0 en medio: compra en 0, vende en 3
]

for i, (entrada, esperado) in enumerate(edgeCases):
    resultado = max_profit(entrada)
    estado = "Success" if resultado == esperado else "Rejected"
    print(f"{estado} caso {1}: max_profit({entrada!r}) -> {resultado} (esperado {esperado})")


# vender un dia posterior a la compra
# de 1 a 0 como minimo pero dan ganancia 0
# rango oficial 0 <= prices[i] <= 10^4.
# solo enteros
# si tenemos dias con el mismo valor la ganacia es 0
