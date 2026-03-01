#salary calculator
class Salary:
    #with error handling
    def __init__(self, hourly_rate, hours_worked):
        self.hourly_rate = hourly_rate
        self.hours_worked = hours_worked
    def calculate_salary(self):
        try:
            salary = self.hourly_rate * self.hours_worked
            return salary
        except TypeError:
            print("Please enter valid numbers for hourly rate and hours worked.")
            return None
# Example usage
hourly_rate = float(input("Enter the hourly rate: "))
hours_worked = float(input("Enter the hours worked: "))
salary = Salary(hourly_rate, hours_worked)
total_salary = salary.calculate_salary()
if total_salary is not None:
    print(f"The total salary is: {total_salary}")
    