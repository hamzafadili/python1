note=float(input("Note sur 20 :"))
if(note>=0 and note<=20):
     if(note>=16):
          print("Tres bien")
     elif(note>=14):
               print("bien")
     elif(note>=12):
               print("Assez bien")
     elif(note>=10):
                    print("Passable")
     else:
                    print("non admis")
else:
     print("Note invalide")