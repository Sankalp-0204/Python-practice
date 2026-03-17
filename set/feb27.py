# k = set()
# print(type(k))
# print(k)

# st = set()
# t = (1,2,3,4)  #yes
# l = [1,2,3,4]   #no
# s2 = {3,4,5,6}  #no
# st.add(10)
# st.add(20.5)
# st.add("Sai")
# st.add(10)
# st.add(False)
# st.add(10)
# st.add(t)
# st.add(l)
# print(st)
# print(len(st))

 s1 = {1,2,3,4}
 s2 = {3,4,5,6} 
s3 = s1.union(s2)
print(s3)

s4 = s1.intersection(s2)
print(s4)

print(s1 | s2)  #union
print(s1 & s2)  #intersection