word='madam'
a=word==word[::-1]
print("Palindrom:",a)

b=input("Enter a  word:")
if  b==b[::-1]:
	print("Entered word is a Palindrome:",b)
else :
	print("Entered word is not Palindrome")


