# 1- a veut None car a est affecte un resultat de fonction double_affiche donc when a  not equal  a number or string so when a affect rappale de fonction and that function print result so when print a affiche none and i think two causes:
# first : a after rappel de fonction rest null 
# second: a contain an result the fonction not return any thing
# 2-def double(x):
#     return x * 2

# assert double(0) == 1
# print("tout va bien") 

# assert double(0) == 1
#            ^^^^^^^^^^^^^^
# AssertionError

# 3-
# n=float(input("Note sur 20 :"))
# text=None
# def mention_note(note):
#      if(note>=0 and note<=20):
#           if(note>=16):
#                text="Tres bien"
#           elif(note>=14):
#                text="bien"
#           elif(note>=12):
#                text="Assez bien"
#           elif(note>=10):
#                text="Passable"
#           else:
#                text="non admis"
#      else:
#           text="Note invalide"
#      return text
# print(mention_note(n))

n=float(input("Note sur 20 :"))
def mention_note(note):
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
mention_note(n)
