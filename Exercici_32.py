def llegir_llista():
    # Prec: -
    # Post: Retorna una llista d'enters fins intro
    l=list()
    e="a"
    while e!="":
        e = input("")
        if e!="":
            l.append(int(e))
    return l

def mostrar_majors_que(t, num):
    #Prec:Donada una tupla de números enters
    #Post:Imprimirà els números de la tupla majors que num
    l = list()
    for e in t:
        if e>num:
            l.append(e)
    print(l)

#Programa principal
t = tuple(llegir_llista())
n = int(input("Número a comparar: "))
mostrar_majors_que(t,n)