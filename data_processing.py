import csv, os

__location__ = os.path.realpath(
    os.path.join(os.getcwd(), os.path.dirname(__file__)))

cities = []
with open(os.path.join(__location__, 'Cities.csv')) as f:
    rows = csv.DictReader(f)
    for r in rows:
        cities.append(dict(r))

# Let's write a function to filter out only items that meet the condition
# Hint: condition will be associated with an anonymous function, e.x., lamdbda x: max(x)
def filter(condition, dict_list):
    temps = []
    for item in dict_list:
        if condition(item):
            temps.append(item)
        return temps
    
# Let's write a function to do aggregation given an aggregation function and an aggregation key
def aggregate(aggregation_key, aggregation_function, dict_list):
    temps = []
    for item in dict_list:
        try:
            temps.append(item[aggregation_key])
        except ValueError:
            temps.append(item[aggregation_key])
    return aggregation_function(temps)

# Print first 5 cities only
for city in cities[:5]:
    print(city)

# Print the average temperature of all the cities
print("The average temperature of all the cities:")
temps = []
for city in cities:
    temps.append(float(city['temperature']))
print(sum(temps)/len(temps))
print()

# Print the average temperature of all the cities
print("The average temperature of all the cities:")
avg_temp = aggregate('temperature', lambda x: sum(x)/len(x), cities)
print(avg_temp)
print()

# Print all cities in Germany
print('City in Germany are:')
filter_list = filter((lambda x: x['country'] == 'Germany'), cities)
print(filter_list)

# Print all cities in Spain with a temperature above 12°C
print('All cities in Spain with a temperature above 12°C are:')
cho_spain_city = filter(lambda x: x['country'] == 'Spain' and float(x['temperature']) > 12.0, cities)
city_list = [[city['city'], city['country'], city['temperature']] for city in cho_spain_city]
for city in city_list:
    print(city)
print()

# Count the number of unique countries
print('Number of unique countries:')
num_country = aggregate('country', lambda x: len(set(x)), cities)
print(num_country)        
print()

# Print the average temperature for all the cities in Germany
print('Average temperatures for all the cities in Germany:')
avg_temp = aggregate('temperature', lambda x: len(set(x)), cities)
print(avg_temp)
print()

# Print the max temperature for all the cities in Italy
print('Max temperature for all cities in Italy:')
max_temp = aggregate('temperature', lambda x: max(x), filter(lambda x: x['country'] == 'Italy', cities))
print(max_temp)
