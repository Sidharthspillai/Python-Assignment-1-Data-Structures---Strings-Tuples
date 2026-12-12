# 1. String concatenation
str1 = "Hello "
str2 = input("Enter your Name: ")
str3 = ", welcome to Python programming"

message = str1 + str2
print(message)

message = message + str3
print(message)

# 2. String slicing and indexing
print("First character:", message[0])
print("Last character:", message[-1])
print("First 5 characters:", message[:5])
print("Last 11 characters:", message[-11:])
print("Reversed:", message[::-1])
print("Sliced word:", message[-18:-12])

# 3. String methods
strM = "Python beginner tutorial"

print("Uppercase:", strM.upper())
print("Lowercase:", strM.lower())
print("Capitalized:", strM.capitalize())
print("Count of 't':", strM.count("t"))
print("After replacement:", strM.replace("Python", "Machine Learning"))

# 4. Tuples

first_tuple = (10, 20, 30)
second_tuple = (40, 50, 60)

# a. Concatenate the two tuples
t_combine = first_tuple + second_tuple
print("Combined tuple:", t_combine)

# b. Repeat the tuple 3 times
print("Repeated tuple:", t_combine * 3)

# c. Access the third element
print("Third element:", t_combine[2])

# d. Access the first three elements
print("First three elements:", t_combine[:3])

# e. Access the last three elements
print("Last three elements:", t_combine[-3:])