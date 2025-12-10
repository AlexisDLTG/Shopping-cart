city_populations = {"New York": 8336817, "Los Angeles": 3979576, "Chicago": 2679044}

def get_city_population(populations, city):
    try:
        return (" The population of", city,"is", populations[city])
    except KeyError:
        raise KeyError(f'City "{city}" not found in population data')

userInput = "Tampa"
print(get_city_population(city_populations, userInput))
