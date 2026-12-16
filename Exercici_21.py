def es_palindrom(paraula):
    """Retorna True si la paraula s'escriu igual d'esquerra a dreta que de dreta a esquerra."""
    paraula = paraula.lower()
    esquerra = 0
    dreta = len(paraula) - 1
    while esquerra < dreta:
        if paraula[esquerra] != paraula[dreta]:
            return False
        esquerra += 1
        dreta -= 1
    return True


for p in ["radar", "ara", "civic", "rallar", "tapat", "simis", "refer", "hola", "Python"]:
    print(p, "->", es_palindrom(p))
