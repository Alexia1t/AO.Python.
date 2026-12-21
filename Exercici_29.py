def num_majuscules(c):
    # Prec: Donada una cadena de caràcters
    # Post: Retorna una llista amb els caràcters en majúscules
    l = list()
    for e in c:
        if e.upper():
            l.append(e)
    return l


# Programa principal
c = input()
print(num_majuscules(c))
