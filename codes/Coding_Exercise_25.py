#A program that print the numbers of days in each month
def leap_year(year):
    """To determine if the year entered is a leap year"""
    if year % 4 == 0:
        if year % 100 == 0:
            if year % 400 == 0:
                return True
            else:
                return False
        else:
            return True
    else:
        return False
        
        
def days_in_months(year, month):
    """To find days in each month"""
    days_list = [31,28,31,30,31,30,31,31,30,31,30,31]
    if leap_year(year) and month == 2:
        return 29
    else:
        return days_list[month - 1]
        
        
year = int(input("Enter a year: "))
month = int(input("Enter a month: "))