# text=input('enter any text: ')
# if ('Make a lot of money'in text or 'buy now' in text or 'subscribe this' in text or 'click this' in text ):
#     print('It\'s a spam ')
# else:
#     print("It is legit")
# name=input('enter your name: ')
# if len(name)>=10:
#     print('username has at least 10 character')
# else:
#     print('username has less than 10 character')
# l1=['shubham','kunal','mahendra','abhishek','piyush']
# name=input('enter a name: ')
# if name in l1:
#     print('your name is in the list')
# else:
#     print('your name is not in the list')
# Take input from user
marks = int(input("Enter your marks: "))

# Validate marks range
if marks < 0 or marks > 100:
    print("Invalid marks")

# Grade calculation
elif marks >= 90:
    print("Grade: Ex")

elif marks >= 80:
    print("Grade: A")

elif marks >= 70:
    print("Grade: B")

elif marks >= 60:
    print("Grade: C")

elif marks >= 50:
    print("Grade: D")

else:
    print("Grade: F")
