dureeEnSecondes=int(input("la duree :"))
heurs=(dureeEnSecondes//3600)
minutes=int((dureeEnSecondes%3600)/60)
secondes=(dureeEnSecondes%3600)%60
print(f"{heurs:02d}h {minutes:02d}m {secondes:02d}s")
