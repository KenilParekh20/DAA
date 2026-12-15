string = "python"
pattern = "th"

#length
X = len(string)
Y = len(pattern)
d = 256

# Hashcode of pattern
sumS = 0
sumP = 0
for i in range(Y):
    sumS += ord(string[i])*(d**(Y-1-i))

for i in range(Y):
    sumP += ord(pattern[i])*(d**(Y-1-i))

if sumS==sumP:
    print("Pattern fount at index 0")

for i in range(Y,X):
    sumS =((sumS-(ord(string[i-Y])*(d**(Y-1))))*d)+ord(string[i])
    
    if sumS==sumP:
        print("Pattern found at index",i-Y+1)