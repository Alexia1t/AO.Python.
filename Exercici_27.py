def llegir_llista():
# Prec: -
# Post: Retorna una llista d'enters fins intro
l=list()
e="a"
while e!="":
    e = input("")
if e!="":
    l.append(e)
return l
def paraula_mes_llarga(l):
#Prec: Donada una llista
#Post: Retorna la paraula més llarga
llarga = ""
for e in l:
if len(e)>len(llarga):
    llarga = e
    return = e
#Programa principal
l = llegir_llista()
print("{}".format(paraula_mes_llarga(l)))
