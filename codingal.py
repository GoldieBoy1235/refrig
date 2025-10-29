file = open('Codingal.txt')
print(file.read())
file.close()


file = open('Codingal.txt','r')
print("\n Read in parts \n")
print(file.read(8))
file.close


file = open('Codingal.txt','a')
file.write("Hi I am penguin and I am 1000 years old")
file.close()


