def merge_sort_alfabetico(lista):
    """Ordena una lista de palabras alfabéticamente usando Merge Sort."""
    
    
    if len(lista) > 1:
        
    
        mitad = len(lista) // 2
        lista_izquierda = lista[:mitad]
        lista_derecha = lista[mitad:]

    
        merge_sort_alfabetico(lista_izquierda)
        merge_sort_alfabetico(lista_derecha)

    
        i = j = k = 0
        
    
        while i < len(lista_izquierda) and j < len(lista_derecha):
    
            if lista_izquierda[i] < lista_derecha[j]:
                lista[k] = lista_izquierda[i]
                i += 1
            else:
                lista[k] = lista_derecha[j]
                j += 1
            k += 1

    
        while i < len(lista_izquierda):
            lista[k] = lista_izquierda[i]
            i += 1
            k += 1

    
        while j < len(lista_derecha):
            lista[k] = lista_derecha[j]
            j += 1
            k += 1


lista_palabras = ["uva", "manzana", "pera", "kiwi", "banana", "cereza"]
print("\n### 2. Merge Sort (Alfabético) ###")
print(f"Lista antes de ordenar: {lista_palabras}")

merge_sort_alfabetico(lista_palabras)

print(f"Lista después de ordenar: {lista_palabras}")