def days_passed(birthday):
    parts = birthday.split("-")
    birth_year = int(parts[2])
    current_year = 2026
    days = 0

    for year in range(birth_year + 1, current_year):
        if year % 400 == 0:
            days = days + 366
        elif year % 100 == 0:
            days = days + 365
        elif year % 4 == 0:
            days = days + 366
        else:
            days = days + 365

    return days

print(days_passed("14-08-2006"))