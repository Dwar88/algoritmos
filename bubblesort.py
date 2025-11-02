def bubble_sort_descendente(lista):
    """Ordena una lista de números de forma descendente usando Bubble Sort."""
    n = len(lista)
    
    
    for i in range(n):
        intercambio_realizado = False
        
        
        for j in range(0, n - i - 1):
            
        
            if lista[j] < lista[j + 1]:
        
                lista[j], lista[j + 1] = lista[j + 1], lista[j]
                intercambio_realizado = True
        
        
        if not intercambio_realizado:
            break


lista_numeros = [64, 34, -12, 25, 22, 11, 90, 34, -5]
print("### 1. Bubble Sort (Descendente) ###")
print(f"Lista antes de ordenar: {lista_numeros}")

bubble_sort_descendente(lista_numeros)

print(f"Lista después de ordenar: {lista_numeros}")