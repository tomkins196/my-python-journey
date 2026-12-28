#4.1.Create a list of 5 favorite movies
movies=["black panther","the last air bender","black hawk","the boy","home"]
movies.append("black panther")
movies.append("the mummy")
print(movies)
#Remove  the second movie from the list
movies.pop(2)
print(movies)
#Print the list in reverse order
movies.reverse()
print(movies)
#check if "The Matrix" is in your list
if "The matrix" in movies:
 print("The matrix is in the movies")
else:
 print("The matrix is not in the movies")
#write a program that checks if a number is positive,negative,or zero
number=int(input("Enter a number"))
if number>0:
 print("The number is postive")
elif number<0:
    print("The number is negative")
else:
    print("The number is zero ")
#Create a simple login system that checks username and password
user_name=input("Enter your name ")
password=input("Enter your password here ")
if user_name=={user_name:password}:
    print("you are successfully logged in ")
else:
    print("you are not logged in")

#A program that tells you what to wear based on the temperature
temp=float(input("Enter the temperature here"))
if temp>=30:
    print("wear shorts and the t-shirts")
elif temp>=20:
    print("wear light clothes")
elif temp>=10:
    print("wear a jacket")
else:
    print("wear a coat")
