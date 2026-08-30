def is_valid(s):
    # Micro validacion
    if len(s) % 2 != 0:
        return False
    
    pila = []
    parejas = {')': '(', '}': '{', ']': '['}

    # Brute force Sol

    for char in s:
        if char in parejas:
            if not pila:
                return False
            if pila[-1] != parejas[char]:
                return False
            pila.pop()
        else:
            pila.append(char)
    return not pila

# --- Test harness ---
casos = [
    ("()",     True),
    ("()[]{}", True),   # varios pares seguidos
    ("(]",     False),  # cierre equivocado
    ("([)]",   False),  # se cruzan: el orden importa
    ("([])",   True),   # anidados correctamente
    ("(",      False),  # abre y nunca cierra
    (")",      False),  # cierra sin haber abierto
    ("",       True),   # string vacío: nada que desbalancear
]

for i, (entrada, esperado) in enumerate(casos):
    resultado = is_valid(entrada)
    estado = "✓" if resultado == esperado else "✗"
    print(f"{estado} caso {i}: is_valid({entrada!r}) -> {resultado} (esperado {esperado})")