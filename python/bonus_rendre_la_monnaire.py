res = int(input("Monnaie à rendre : "))

print(f"Billets de 50 : {res // 50}")
res = res % 50
print(f"Billets de 20 : {res // 20}")
res = res % 20
print(f"Pièces de 10 : {res // 10}")
res = res % 10
print(f"Pièces de 5 : {res // 5}")
res = res % 5
print(f"Pièces de 2 : {res // 2}")
res = res % 2
print(f"Pièces de 1 : {res}")