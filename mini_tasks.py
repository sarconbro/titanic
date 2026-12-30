from load_data import load_data

all_data = load_data()
print(all_data.keys())

print(len(all_data))  # expected 2 (how many elements in all_data)
print(len(all_data["data"]))  # expected 500 (how many ships in the file)

print("\nAll Ship Names:")
ships = all_data["data"]
for ship in ships:
    print(ship["SHIPNAME"])  # all names of all ships

print("\nAll Countries:")
for ship in ships:
    print(ship["COUNTRY"])  # all countries of all ships

print("\nNo Duplicates in Countries")
countries = set()
for ship in ships:
    countries.add(ship["COUNTRY"])
for country in countries:
    print(country)
