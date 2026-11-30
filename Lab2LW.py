#Lab 3 Levi Wickham
#I did some research to add a timing effect to my program to make it more fun
import time
name=(input("What is your name? "))
print ("Provide 3 integers you would like sorted for a, b and c")
a=int(input("Enter the integer for a-"))
b=int(input("Enter the integer for b-"))
c=int(input("Enter the integer for c-"))
print("Thank you", name)
print("Thinking...")
time.sleep(3)
print("Intergers provided", a, b, c) 
time.sleep(1)
print("Providing sorted list from smallest to largest...")
time.sleep(1)
if a <= b and b <= c:
    print(a, b, c)
elif a <= c and c <= b:
    print(a, c, b)
elif b <= a and a <= c:
    print(b, a, c)
elif b <= c and c <= a:
    print(b, c, a)
elif c <= a and a <= b:
    print(c, a, b)
else:
    print(c, b, a)