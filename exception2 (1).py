marks=50
if(marks==50):
    print("you got good marks")
try:
   list=[1,2,4,5,6]
   print(list[6])

except IndexError:
    print("This is out of Index")

finally:
   print(" The code executed successfully")
