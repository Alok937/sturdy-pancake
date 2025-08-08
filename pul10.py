celsius_temps = [36.5, 37.0, 39.2, 35.6, 38.7]
fahrenheit_temps = list(map(lambda c: (c * 9/5) + 32, celsius_temps))
temps_above_100 = list(filter(lambda f: f > 100, fahrenheit_temps))
print("Fahrenheit temperatures:", fahrenheit_temps)
print("Temperatures above 100°F:", temps_above_100)
