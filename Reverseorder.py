num = int(input("Enter a numer:\n"))
temp = num
reverse = 0
while temp > 0:
    digit = temp % 10
    reverse = reverse * 10 + digit
    temp //= 10
    print("The reverse of", num, "is", reverse)