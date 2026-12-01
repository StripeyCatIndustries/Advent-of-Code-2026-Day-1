#Advent of Code 2026 Day 1 Solution  

file = open("./input_1.txt", "r")
str_numbers = file.read()
print(str_numbers)
file.close()

print(type(str_numbers))

str_numbers_split=str_numbers.split("\n")
print(type(str_numbers_split))

print(str_numbers_split)
str_numbers_split.pop()

numbers=[]

index=0
for str_number in str_numbers_split:
    print(index)
    numbers.append(int(str_number))
    index=index+1

print("Int numbers:")    
print(numbers)
print(" ")


kvp_numbers={}

for number in numbers:
    if number in kvp_numbers:
        kvp_numbers[number]=kvp_numbers[number]+1
    else:
        kvp_numbers[number]=1

print(kvp_numbers)

asc = {k: v for k, v in sorted(kvp_numbers.items(), key=lambda item: item[1])}

print("Sorted by value:")
print(asc)
print("3 most common:")
print(list(asc.items())[-3:])
print(list(asc.items())[-1])
print(list(asc.items())[-2])
print(list(asc.items())[-3])
print(list(asc.items())[-1][0] * list(asc.items())[-2][0] * list(asc.items())[-3][0])

print("3 least common:")
print(list(asc.items())[0])
print(list(asc.items())[1])
print(list(asc.items())[2])

print(list(asc.items())[0][0] * list(asc.items())[1][0] * list(asc.items())[2][0])
