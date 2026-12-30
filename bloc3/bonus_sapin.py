hauteur=int(input("hauteur:"))
i=0
espace=hauteur-1
etoile=1
while(i<hauteur):
     print(f"{(" ")*espace}{"*"*etoile}{(" ")*espace}")
     espace=espace-1
     etoile=etoile+2
     i=i+1

