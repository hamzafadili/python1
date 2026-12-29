firstNumber=int(input("premiere nombre:"))
secondNumber=int(input("deuxieme nombre:"))

if(firstNumber==0 or secondNumber==0):
     print("produit nul")
elif(firstNumber<0 or secondNumber<0):
     print("produit negatif")
else:
     print("produit positif")