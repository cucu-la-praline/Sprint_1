world_champions = {
    2002: 'Бразилия',
    2006: 'Италия',
    2010: 'Испания',
    2014: 'Германия',
    2018: 'Франция',
}
country = 'Италия'
country_list = []

for i in world_champions:       
    print(i,"-", world_champions[i])
    country_list.append(world_champions[i])

if country in country_list:
    print('Италия cтановилась чемпионом мира по футболу в 21 веке!')
else:
    print('Италия не выигрывала чемпионат мира по футболу в 21 веке.')