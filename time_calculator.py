def add_time(start, duration, day=0):
    day_list=['monday','tuesday','wednesday','thursday','friday','saturday','sunday']
    start = start.split()
    hrs,mins = map(int,start[0].split(":"))
    hrs2,mins2 = map(int,duration.split(":"))
    if(start[1]=='PM'): hrs+=12
    hrs+=hrs2
    mins+=mins2
    hrs+=(mins//60)
    mins%=60
    # adds 0 in front of min for formatting
    x = "0" if mins<10 else ""
    hr = hrs%12 if hrs%12!=0 else 12
    new_time = f"{hr}:{x + str(mins)}"
    new_time+=(" PM" if hrs%24>=12 else " AM")

    if(day!=0):
        i = day_list.index(day.lower())
        new_time+=", "+day_list[(i+hrs//24)%7].capitalize()        

    if hrs>=48:
        new_time+=f" ({hrs//24} days later)"
    elif hrs>=24:

        new_time+=" (next day)"


    return new_time

print(add_time('8:16 PM', '466:02', 'tuesday'))