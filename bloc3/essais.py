# total = 0
# for n in range(1, 4):
#     total = total + n
#     print("tour", n, "total", total)
# n=1
# total=0+1
# n=2
# total=1+2
# n=3
# total=3+3
# n=4 nous sortie car range de 1 a 4 and 4 exclus donc total=6
# n = 1
# while n <= 3:
#      print("n à la sortie :", n)
# si enleve n=n+1 nous avons devenu un boucle infinie
for i in range(1,10):
     if(i==4):
          continue;
     if(i==8):
          break;
     print(i)
# 1 2 3 5 6 7
while(True):
     mot=input("donner un mot:")
     if(mot=="stop"):
          break