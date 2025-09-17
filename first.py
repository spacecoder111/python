print('hello')
help(print)
planet=['mercury', 'venus', 'earth', 'mars', 'jupiter', 'saturn', 'uranus', 'neptune']
print (planet[0:3])
print (planet[3:6])
print (planet[6:8])
print (planet[0:8:3])


print(len(planet))
print(sorted(planet))
planet.append('pluto')
print (planet)
planet
planet.sort()
print(planet)
planet.pop()
print(planet)
print("earth" in planet)
print(planet.index('earth'))
print(planet.count('earth'))
print(planet[-1][3])
for i in range(0, len(planet)):
    print(planet[i], end=' ')
for planets in planet:
    print(planets,end=' ')

help(str.isdigit)
