def insertion_sort_alfabetico(lista):
    """Ordena una lista de nombres alfabéticamente usando Insertion Sort."""
    
   
    for i in range(1, len(lista)):
        
   
        clave = lista[i]
        
   
        j = i - 1

   
        while j >= 0 and lista[j] > clave:
            lista[j + 1] = lista[j]  
            j -= 1
        
        
        lista[j + 1] = clave


lista_nombres = ["Sofía", "Carlos", "Ana", "David", "Beatriz", "Elena"]
print("\n### 3. Insertion Sort (Alfabético) ###")
print(f"Lista antes de ordenar: {lista_nombres}")

insertion_sort_alfabetico(lista_nombres)

print(f"Lista después de ordenar: {lista_nombres}")