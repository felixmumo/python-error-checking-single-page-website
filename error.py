#error checking values cant be 0
def error_checking(value):
    if value == 0:
        raise ValueError("Value cannot be 0")
#error checking values cant be negative
def error_checking_negative(value):
    if value < 0:
        raise ValueError("Value cannot be negative")
#error checking values cant be greater than 100
def error_checking_greater_than_100(value):
    if value > 100:
        raise ValueError("Value cannot be greater than 100")
#error checking values cant be less than 0
def error_checking_less_than_0(value):
    if value < 0:
        raise ValueError("Value cannot be less than 0")
#error checking values cant be greater than 1000
def error_checking_greater_than_1000(value):
    if value > 1000:
        raise ValueError("Value cannot be greater than 1000")
    #input age via keyboard and check for errors
def input_age():
    while True:
        try:
            age = int(input("Enter your age: "))
            error_checking(age)
            error_checking_negative(age)
            error_checking_greater_than_100(age)
            return age
        except ValueError as e:
            print(e)
