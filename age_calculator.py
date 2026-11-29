from datetime import date, datetime, timedelta 

print("===== AGE CALCULATOR =====")

birth_year = int(input("Enter your birth year: "))
birth_month = int(input("Enter your birth month: "))
birth_day = int(input("Enter your birth day: "))

birth_date = date(birth_year, birth_month, birth_day)
today = date.today()

if birth_date > today:
    print("Invalid date of birth!")
else:
    years = today.year - birth_date.year
    months = today.month - birth_date.month
    days = today.day - birth_date.day

    if days < 0:
        previous_month = today.replace(day=1) - timedelta(days=1)
        days += previous_month.day
        months -= 1

        if months < 0:
            months += 12
            years -= 1

    print("\n ===== YOUR AGE =====")
    print("Years: ", years)
    print("Months: ", months)
    print("Days: ", days)

