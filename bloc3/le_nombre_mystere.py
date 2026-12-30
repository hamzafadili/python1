count=0
while(True):
     num=int(input("num:"))
     count=count+1
     if(num==37):
          print(f"Bravo, trouvé en {count} essais")
          break
     if(num<37):
          print("trop petit")
     else:
          print("trop grand")
     
