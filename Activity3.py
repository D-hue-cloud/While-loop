#take input from user
num=int(input("Enter a number: (We'll check if its an Armstrong number)  "))
#initialise sum
sum=0

#find the cube of each digit
temp=num
while temp>0:
    digit = temp%10
    sum += digit ** 3
    temp //= 10

#display the result
if num == sum:
    print(num, "is an Armstrong number!! We wish you well on this momentous occasion!")
else:
    print("I'm afraid that", num, "is not an Armstrong number... My condolences!")