# a = 10
# b = 20

# a, b = b, a
# temp = a + b
# # temp = 30, a = 10, b = 20
# a = temp - a
# # temp = 30, a = 20, b = 20
# b = temp - b
# # temp = 30, a = 20, b = 10

# a = 10, b = 20

# a = a + b
# # a = 30 b = 20
# b = a - b
# # a = 30 b = 10
# a = a - b

# print(a)
# print(b)

# Date - 10th Feb

# if - only for single condition
# if and else: two condition only
# if elif: more than two condition

# nested if - condition under condition

# without if you can't write else

# marks = 80;
# if makrs > 80 && marks <= 90

# write a program - to print the grade of students, if student score
# 90 above - A+, 80 to 90 - A, 70 to 80 - B+, 60 to 70 - B, 50 to 60 - C, below 50 fail


# if marks > 90:
#     print("A+")
# elif marks :

# elif marks:

# else:

# mks = 70;

# if mks > 90:
#     print("A+");
# elif mks > 70 and mks <= 80:
#     print("B+");
# elif mks > 80 and mks <= 90: 
#     print("A")
# elif mks > 50 and mks <= 60:
#     print("C")
# elif mks > 60 and mks <= 70:
#     print("B");
# else:
#     print("Fail")


# for i in range(100):
#     print(i)

# # three type of range 
# range(10) - start - 0 , end = n - 1, 
# range(5, 51) - start - 5, end - n- 1
# range(50, 5, -1) start - 50, end - 6, step = -1
# range(5, 50, 2) start - 5, end - 49, step = 2


# for(let i = 0 ; i <= 10, i = i + 2){
#     console.log(i)
# }

# for i in range(41, 11, -5):
#     print(i)
# num = 5
# while num > 0:
#     print(num)
#     num = num - 1


# 
# for i in range(10):
#     if i % 2 == 0 : 
#         # continue;
#         print(i)
#         break
#         # pass;
#     print(i)
#     # 1, 3, 5, 7, 9



# print(input("Enter first number: "))
# num1 = int(input("Enter first number: "));
# print(type(num1))

# print("This is a Message.")
# num = 10
# print(num)

# 12/ 02/ 2026
# print("12", "02", "2026", sep=' / ')
# 12 - 02 - 2026
# print("12", "02", "2026", sep=' - ')

# print("Hello", end=" ")
# print("Hello")

# num1 = "1"
# num2 = 3 + 0j
# print(int(num1) + num2)
# # print(type(num1 + num2))



# if 2 % 2 == 0:
#     print("even")

# Find the largest number in a list.
# lists = [21,34,65,78,1,3]
# maxNum = lists[0];
# for i in range(len(lists)):
#     if maxNum > lists[i]:
#         maxNum = lists[i]
    
# print(maxNum)
# Find the second smallest and second largest

# Bank

# fetch Bal, add Amount


# class Bank:
#     # amount = 10000
#     def __init__(self, addAmount):
#         self.addAmount = addAmount

#     def getBal(self):
#         amount = amount + self.addAmount
#         return amount
# ICICI = Bank(2000)
# print(ICICI.getBal())


# class Bank:
#     # creating constructor
#     def __init__(self, bal):
#         self.bal = bal
#     # deposite
#     def deposite(self, amount):
#         self.bal = self.bal + amount
#         return self.bal
    
#     # for withdraw
#     def withdraw(self, amountW):
#         self.bal = self.bal - amountW
#         return self.bal

# ICICI = Bank(10000)
# print(ICICI.deposite(2000))
# print(ICICI.withdraw(4000))





# # find the second highest and second lowest 
# def findNumber(lists):
#     maxNum = 0;
#     secondMax = 0;
    
#     for i in range(len(lists)):
#         if lists[i] > maxNum: 
#             maxNum = lists[i]

#     for i in range(len(lists)):
#         if lists[i] > secondMax and lists[i] != maxNum:
#             secondMax = lists[i];
#     return secondMax

# print(findNumber(lists))

# student = { "name": "Abc", "rollNo": 12212, "year": 2023 }

# for data, index in enumerate(student):
#     print(data, index, student[index])

# lists = [12, 95, 78, 34, 32, 56, 23]

# for data, index in enumerate(lists):
#     print(data, index)

# find the sum of list elements
lists = [12, 95, 78, 34, 32, 56, 23]

# s -1 
sum = 0;
for i in lists:
    sum = sum + i

print(sum)

# s - 2
for i in range(len(lists)):
    sum = sum + lists[i]

