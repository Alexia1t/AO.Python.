def superposicio(llista1, llista2):
    """Retorna True si les dues llistes tenen almenys un element en comú."""
    for x in llista1:
        if x in llista2:
            return True
    return False


print(superposicio([1, 2, 3], [4, 5, 3]))
print(superposicio([1, 2, 3], [4, 5, 6]))  
print(superposicio(["a", "b"], ["c", "b"]))     
print(superposicio([], [1, 2])) 
