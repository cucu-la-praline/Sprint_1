values = '1h 45m,360s,25m,30m 120s,2h 60s'
values_list = values.split(',')
total_min = 0

for value in values_list:
    for i in value.split():
        if 'h' in i:
            digit = int(i.replace('h', ''))
            count_min = digit % 60 * 60
            total_min += count_min
        if 'm' in i:
            digit = int(i.replace('m', ''))
            total_min += digit
        if 's' in i:
            digit = int(i.replace('s', ''))
            count_min = digit // 60
            total_min += count_min
        
print(f"Общее количество минут: {total_min}")