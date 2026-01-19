#Bitwise Operators

p = 5
print(bin(p))

q = 12
print(bin(q))

result = p & q
print(bin(result))

print('result AND : ',bin(p & q)) # 0100 -> 4
print('result OR : ',bin(p | q)) # 1101
print('result XOR : ',bin(p ^ q)) # 1001

# a = 3
# b = 4
# print('AND : ',bin(a and b))
# print('OR : ',hex(a | b))
# print('AND : ',oct(a and b))

x=12
print(bin(x))
print('Left Shift : ',(x << 2))  # 12 * 2^2 = 48
print('Right Shift : ',(x >> 2)) # 12 / 2^2 = 3















