# #需求：往控制台中输出Hello World，Hello Python
# print("Hello World")
# print("Hello Python")
# print("--------------")
# n=int(input("请输入数字："))
# print(f"{n}是大于10小于20：")
# if 10<= n<=20:
#     print("是")
# else:
#     print("否")
# years=int(input("请输入年份："))
#
# def is_leap_year(years):
#     if years % 4 == 0 and years % 100 != 0 or years % 400 == 0:
#         return True
#     else:
#         return False
# if is_leap_year(years):
#     print("闰年")
# else:
#     print("平年")

# num=int(input("请输入数字："))
# if num>0:
#     print("正数")
# elif num==0:
#     print("零")
# else:
#     print("负数")
"""
a=int(input("三角形的第一个边长："))
b=int(input("三角形的第二个边长："))
c=int(input("三角形的第三个边长："))
if a+b>c and a+c>b and b+c>a:
    if a == b == c:
        print("等边三角形")
    elif a == b or a == c or b == c:
        print("等腰三角形")
    elif a ** 2 + b ** 2 == c ** 2 or a ** 2 + c ** 2 == b ** 2 or b ** 2 + c ** 2 == a ** 2:
        print("直角三角形")
    else:
        print("普通三角形")
else:
    print("不是三角形")
"""
""""
num1=float(input("请输入数字："))
num2=float(input("请输入数字："))
opera=input("请输入运算符：")
match opera:
    case "+":
        print(num1+num2)
    case "-":
        print(num1-num2)
    case "*":
        print(num1*num2)
    case "/":
        print(num1/num2)
    case _:
        print("输入错误")
"""
"""""
n=int(input("请输入循环次数："))
i=0
while i<n:
    print(f"这是第{i+1}次循环")
    i+=1
"""
"""
msg=input("请输入内容：")
for n in msg:
    print( n,end="")
else:
    print("\n循环结束")
"""
"""
for i in range(1,10):
    for j in range(1,i+1):
        print(f"{i}*{j}={i*j}",end="\t")
    print()
"""

num=[1,2,3,4,5,6,7,8,9]
# print(num[-1:-4:-1])