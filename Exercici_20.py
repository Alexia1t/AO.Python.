def invertir(a):
#Prec: Donada una cadena de caràcters
#Post: Ens retorna la inversa de la cadena
    return a[::-1]

def palindrom(a):
#Prec: Donada una cadena de caràcters
#Post: Ens retorna True si ho és i False si no ho és
    if a == a[::-1]:
        return True
    else:
        return False

#Programa principal
c = input("")
print(invertir(c))
d = input("")
if palindrom(d):
    print("La cadena {} és palídrom!".format(d))
else:
    print("La cadena {} no és palídrom!".format(d))
