def llegir(anya):
    # Prec: -
    # Post: Retorna un lista amb nom, data naixement i edat
    l = list()
    nom="a"
    while nom!="":
        e=list()
        nom = input("Nom: ")
        if nom!="":
            e.append(nom)
            anyn = input("Format dd/mm/aaaa: ")
            e.append(anyn)
            edat = int(anya[len(anya)-4:]) - int(anyn[len(anyn)-4:])
            mes = int(anya[3:5])-int(anyn[3:5])
            if mes <0:
                edat = edat -1
            else:
                dia = int(anya[:2])-int(anyn[:2])
                if dia <0:
                    edat = edat -1
            e.append(edat)
            l.append(e)
    return l

#Programa principal
anya = input("Format dd/mm/aaaa: ")
l = llegir(anya)
print("Nom \t Data naixement \t Anys que té")
for e in l:
    print("{} \t {} \t {}".format(e[0], e[1], e[2]))