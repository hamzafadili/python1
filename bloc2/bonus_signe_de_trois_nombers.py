a=int(input("a:"))
b=int(input("b:"))
c=int(input("c:"))
if(a==0 or b==0 or c==0):
     print("nul")
else :
     if(a<0 and b<0 and c<0):
          print("negative")
     elif(a<0 and(b<0 or c<0) ):
          print("positive")
     elif(b<0 and(c<0 or a<0) ):
          print("positive")
     elif(c<0 and(b<0 or a<0) ):
          print("positive")
     if(a<0 or b<0 or c<0):
          print("negative")
     else:
          print("positive")