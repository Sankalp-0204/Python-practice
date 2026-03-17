#complex data type
#for mathematical computations used in img and video processing
#to declare a binary number type 0b or 0B before number
# v = 0b110
# print(v) #answer in the console comes out to be 6 because internally binary,octal and hexadecimal numbers converts into decimal numbers

#octal numbers command used before numbers is 0o or 0O
# v = 0o1234
# print(v) #again internally octal number is converted into decimal

#Hexadecimal numbers  use command 0x or 0X before numbers
# v = 0xFace
# print(v)
#now if u see above the all the number systems are getting converted into decimals but if we dont want that we do below things

#build in functions
# bin()
# oct()
# hex()

# d = 19

r1 = bin(1)
print(r1)
print(type(r1))
# r2 = oct(d)
# r3 = hex(d)
r4 = bin(6)
print(r1 + r4)
i1 = int("0b1", 2)
i2 = int("1110", 2)
i3 = i1 + i2
r5 = bin(i3),
print(r5)
# i1 = int("0b1", 2)
# r3 = bin(i1)
# print(r3)

# c4 = complex(0o1234, 0xface)
# print(c4)

#H.W accept decimal numbers from console/terminal and convert that into binary , octal , hexadecimal number system and display on terminal again.
#2. accept binary octal or hexadecimal from use and convert it into decimal and display on console , also take the base input