# 1-(12:int),(12.5:float),("12":string)
# TypeInt=12;
# TypeFloat=12.5;
# TypeString="12";
# print(type(TypeInt),type(TypeFloat),type(TypeString))
#2- num=int(input("donner un nombre:"))
# sans int variable stocke la valeur en chaine de caractere .le variable num apres applique les operations de calcul faite un concatenation
# print(num*2)
#3- a=1;
# b=2;
# c=a;
# a=b;
# b=c
# print(a,b,c)

# number=int(input("donner un nomber:"))
# if(number % 2 ==0):
#      print(f"{number} est paire")
# else:
#      print(f"{number} est impaire")
note=int(input("donner votre note:"))
# if(note>=10):
#      print("1")
# if(note>=14):
#      print("2")
# note>=10 est la premiere toujour soit avec if or elif parce que interprete start de haut a dessus donc le cas de si les conditions correctes applique afichage de les deux otherwise le cas de sinon suffit un condition correct 
if(note>=0 and note<=20):
     print("yes")
else:
     print("no")