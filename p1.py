a=121
if str(a)==str(a)[::-1]:
   print(a,"it's a palindrome")
else:
   print(a,"it's not a palindrome")





positive_list = []
negative_list = []

for i in range(-25, 26):
    if i > 0:
        positive_list.append(i)
    elif i < 0:
        negative_list.append(i)

print("Positive Numbers:", positive_list)
print("Negative Numbers:", negative_list)
