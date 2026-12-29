prix=float(input("le prix:"))
heure=int(input("heure :"))
prixAPayer=None
if(heure>=0 and heure<=23):
     if(heure>=20 or heure<6):
          prixAPayer=prix*1.5
          print(f"Prix au compteur :{prix}")
          print(f"Heure (0 à 23) :{heure}")
          print(f"À payer :{prixAPayer:.2f} DH")
     else:
          prixAPayer=prix
          print(f"Prix au compteur :{prix}")
          print(f"Heure (0 à 23) :{heure}")
          print(f"À payer :{prixAPayer:.2f} DH")
else:
     print("erreur");
