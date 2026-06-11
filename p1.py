a=121
if str(a)==str(a)[::-1]:
   print(a,"it's a palindrome")
else:
   print(a,"it's not a palindrome")




positive = []
negative = []
zero = []

a1 = list(range(-25, 26))

for i in a1:
    if  i > 0:
     positive.append(i)
     elif i < 0:
     negative.append(i)
else:
    zero.append(i)



print("positive", positive)
print ("negative", negative)
print("zero", zero)

