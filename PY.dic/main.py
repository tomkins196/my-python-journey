#exercise
#create a dictionary for a person with name,age,city
person={
     "name":"Ben",
     "age":"23",
     "city":"kampala"
 }
person["job"]="carpenter"
print(person)
#3create a dictonary of 3 contacts(name:phone number)
contacts={
    "Ben":"0751758899",
    "Tom":"0788999654",
    "Mark":"078899556"
}
#write a program to look up a phone number by name
name=input("enter your name here  ")
if name in contacts:
    print("phone number:",contacts[name])
else:
    print("contacts not found")