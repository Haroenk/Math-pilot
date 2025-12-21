def Doomsday(x):
    parts = x.split()
    year = int(parts[2])
    month = int(parts[1])
    day = int(parts[0])

    century = year // 100
    ye_xx = (year) % 100

    century_anchor = (5 * (century % 4) % 7 + 2)

    a = ye_xx // 12
    b = ye_xx % 12
    c = ye_xx // 4

    year_day = (century_anchor + (a + b + c)) % 7

    DD_m_nl = [3, 28, 14, 4, 9, 6, 11, 8, 5, 10, 7, 12]
    DD_m_l = [4, 29, 14, 4, 9, 6, 11, 8, 5, 10, 7, 12]
    
    leap = (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0)

    if leap:
        doomsday_date = DD_m_l[month - 1]
    else:
        doomsday_date = DD_m_nl[month - 1]
    
    difference = (day - doomsday_date) % 7
    number_day = (difference + year_day) % 7

    weekday = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
    print(century_anchor)
    print(year_day)
    print(number_day)


    return weekday[number_day]


y = input()
print(Doomsday(y))