prix_a_payer=None
def prix_course(compteur, heure):
     if(heure>24 or heure<=0):
          prix_a_payer=0
     elif(heure>=20 or heure<6):
          prix_a_payer=compteur * 1.5
     else:
          prix_a_payer=compteur
     
     return prix_a_payer
print(prix_course(10,6))
assert prix_course(10,16)==10
assert prix_course(10,20)==15
assert prix_course(10,5)==15
print("tout va bien")
