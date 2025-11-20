myString = "This is a string."
print(myString)
print(type(myString))
print(myString + " is of the data type " + str(type(myString)))

firstString = "water"
secondString = "fall"
thirdString = firstString + secondString
print(thirdString)

name = input("Qual é o seu nome? ")
print(name)

color = input("Qual é sua cor favorita?  ")
animal = input("Qual é seu animal favorito?  ")

print("{}, você gosta de um {} {}!".format(name,color,animal))