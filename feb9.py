petrol_price = 103.70
balance = 60.88
overs = 3.3
# print("petrol_price is", petrol_price)
# print(type(petrol_price))

#to add comment to whole code select all of it and control+backslash
# when we declare boolean data type some flgs need to be defined , example is_secured = true , is_present = true for example of privacy setting on insta
#to make private or public account the toggle is displaced that is done in backend with the  help of flags.

is_present =  True
is_secured = True
is_active = True
# print(is_present)
# print(type(is_present))
res = is_present + is_active
# print(res) #answer comes as 2 as the above variables have internal value 1 respectively. Internal value of true = 1 and false = 0
# print(type(res))
# print(float(True))

#int()
#float()
#bool()are build in functions
print(id(petrol_price))
print(id(balance))
print(id(overs))
print(id(is_present))
print(id(issecured))
print(id(is_active))
print(id(res))