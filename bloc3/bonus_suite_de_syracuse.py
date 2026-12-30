# 6 3 10 5 16 8 4 2 1
num=int(input("depart:"))
etape=0
max=0
while(True):
     if(num==1):
          break
     elif(num%2==0):
          num=num/2
     else:
          num=(num*3)+1
     if(num>max):
          max=num
     etape=etape+1

print(max,etape)  
          
