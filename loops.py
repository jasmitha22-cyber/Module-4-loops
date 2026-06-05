#for loop pattern
for num in range(2, n+1):
    for i in range(2, num):
        if num % i == 0:
            break
    else:
        print(num)

#while loop pattern
 n = int(input("Enter n: "))
for i in range(1, n+1):
    print(i * n)

#break statement
for i in range(1, 11):
    if i == 6:
        break
    print(i)

#continue statement
for i in range(1, 11):
    if i == 6:
        continue
    print(i)
