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
    
# Print all cities in Germany
filter_list = filter((lambda x: x['country'] == 'Germany'), cities)
print(filter_list)
         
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
temps = [float(city['temperature']) for city in cities]
print(sum(temps)/len(temps))
print()

# Print all cities in Germany
print('All cities in Geramany:')
temps = []
for city in cities:
    if city['country'] == 'Germany':
        temps.append(city)

for ans in temps:
    print(ans)

print()        

# Print all cities in Spain with a temperature above 12°C
print('All cities in Spain with a temperature above 12°C:')
temps = []
for city in cities:
    if city['country'] == 'Spain' and float(city['temperature']) > 12:
        temps.append(city)
for ans in temps:
    print(ans)

print()

# Count the number of unique countries
print('Number of unique countries:')
temps = []
for city in cities:
    if city['country'] not in temps:
        temps.append(city['country'])
print(len(temps))        
print()

# Print the average temperature for all the cities in Germany
print('Average temperatures for all the cities in Germany:')
temps = []
for city in cities:
    if city['country'] == 'Germany':
        temps.append(float(city['temperature']))
print(sum(temps)/len(temps))
print()

# Print the max temperature for all the cities in Italy
print('Max temperature for all cities in Italy:')
temps = []
for city in cities:
    if city['country'] == 'Italy':
        temps.append(float(city['temperature']))
print(max(temps))
