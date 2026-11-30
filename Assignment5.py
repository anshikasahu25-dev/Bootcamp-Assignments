#  5 -Assignment 


# 1.Write a program to find and print all prime numbers between 2 and 50 using nested loops.
# 2. Fibonacci Sequence
# Generate the first 10 numbers of the Fibonacci sequence using a while loop and multiple assignment.


# ques 1.Prime Numbers using Nested Loops

for num in range(2, 51):
    for i in range(2, num):
        if num % i == 0:
            break
    else:
        print(num)



# ques 2.Fibonacci Sequence using While Loop

a = 0
b = 1
count = 0

while count < 10:
    print(a)
    a, b = b, a + b
    count += 1
