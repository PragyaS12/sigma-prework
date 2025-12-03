from datetime import datetime


def calculate_age(date_string):
    birth_date = datetime.strptime(date_string, "%d-%m-%Y")
    today = datetime.today()
    age = today.year - birth_date.year
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age = age - 1
    return age


print(calculate_age("01-01-1990"))
