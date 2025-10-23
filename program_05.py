date = input("Enter a date in yyy-mm-dd: ")

extract_date = lambda d: d.split('-')

year, month, day = extract_date(date)

print("Year:", year)
print("Month:", month)
print("Day:", day)
