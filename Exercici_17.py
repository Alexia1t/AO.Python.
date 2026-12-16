def longitud(seq):
    """Retorna el nombre d'elements d'una llista o cadena (sense usar len)."""
    comptador = 0
    for _ in seq:
        comptador += 1
    return comptador


print(longitud([1, 2, 3, 4]))          
print(longitud("Hola món"))            
print(longitud([]))                    
print(longitud(""))                    
print(longitud(["a", "b", "c"]))
