article=input("donner votre article:");
prix=float(input("le prix:"));
quantite=int(input("la qunatite:"))
remise=float(input("la remise en %:"))
print(f"{quantite} x {article}")
total=(quantite*prix)
remiseEnCalcul=(total*remise)/100
totalPayer=total-remiseEnCalcul
print(f"Total :{total:.2f}")
print(f"Remise :{remiseEnCalcul:.2f}")
print(f"A payer :{totalPayer:.2f}")
