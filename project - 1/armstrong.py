num = int(input())

digits = len(str(num))

temp = num
total = 0

while temp > 0:
    digit = temp % 10
    total += digit ** digits
    temp //= 10

print(total == num)