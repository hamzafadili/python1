volume=float(input("Volume en m³ :"))
firstSix=12  
secondeFourteen=70
if(volume>20):
     print(f"{firstSix+secondeFourteen+((volume-20)*8):.2f} DH")
elif(volume<=20 and volume>6):
     print(f"{firstSix+((volume-6 )*5):.2f} DH")
elif(volume<=6):
      print(f"{volume*2:.2f} DH")

else:
     print("erreur")