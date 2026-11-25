# ValueError
try:
    age = int('banana')
except ValueError:
    print("ValueError: Oops, looks like you tried to convert something that isn't a number")
else:
    print(age)
finally:
    print("Let's try another one...")

print()


import math
try:
    root = math.sqrt(-9)
except ValueError:
    print('ValueError: Oops, you cannot take the square root of a negative number')
else:
    print(root)
finally:
    print("Let's try another one...")

print()


try:
    m = banana
except NameError:
    print('NameError: Oops, looks like you tried to assign an undefined object to a variable')
else:
    print(m)
finally:
    print("Let's try another one...")

print()


try:
    total = '5' + 3
except TypeError:
    print('TypeError: Oops, you cannot add a string and a number together')
else:
    print(total)
finally:
    print("Let's try another one...")

print()


try:
    eval('x ===== 5')
except SyntaxError:
    print('SyntaxError: Oops, that code is not valid Python')
else:
    print('No syntax problem')
finally:
    print("Let's try another one...")