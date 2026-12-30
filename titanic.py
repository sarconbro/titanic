from load_data import load_data


all_data = load_data()


def show_menu():
    """Print welcome message."""
    print("Welcome to the Ships CLI!\n"
          "Enter 'help' to view available commands.")


def get_command():
    """Ask until a valid command is entered; return command and number."""
    while True:
        answer = input("").strip().split()
        if not answer:
            continue
        if answer[0].lower() in AVAILABLE_COMMANDS:
            command = answer[0].lower()
            if len(answer) > 1:
                if answer[1].isdigit():
                    num_countries = int(answer[1])
                    return command, num_countries
            return command, None
        print("Unknown command: " + " ".join(answer))


def show_help(_num_countries=None):
    """Display list of available commands."""
    print("Available commands:")
    for command in AVAILABLE_COMMANDS.values():
        print(command["display"])


def show_countries(_num_countries=None):
    """Display list of all countries without duplicates, alphabetically."""
    ships = all_data["data"]
    countries = set()
    for ship in ships:
        countries.add(ship["COUNTRY"])
    countries = sorted(countries)
    for country in countries:
        print(country)


def top_countries(num_countries):
    """Display the top N countries and the count of their ships."""
    ships = all_data["data"]
    countries_counter = {}
    for ship in ships:
        country = ship["COUNTRY"]
        countries_counter[country] = countries_counter.get(country, 0) + 1

    countries_by_count = sorted(countries_counter, key=countries_counter.get,
                                reverse=True)
    for country in countries_by_count[:num_countries]:
        print(f"{country}: {countries_counter[country]}")


def ships_by_types(_num_countries=None):
    """Display how many ships there are of each type."""
    ships = all_data["data"]
    ship_types_counter = {}
    for ship in ships:
        ship_type = ship["TYPE_SUMMARY"]
        ship_types_counter[ship_type] = (
                ship_types_counter.get(ship_type, 0) + 1)

    for ship_type, count in ship_types_counter.items():
        print(f"{ship_type}: {count}")


def search_ship(_num_countries=None):
    """Search ships by name, case insensitive and partial."""
    query = input("Enter a search term: ").strip()
    ships = all_data["data"]
    found = False
    for ship in ships:
        if query.lower() in ship["SHIPNAME"].lower():
            print(ship["SHIPNAME"])
            found = True
    if not found:
        print("No ship found.")


AVAILABLE_COMMANDS = {"help": {"function": show_help, "display": "help"},
                      "show_countries": {"function": show_countries,
                                         "display": "show_countries"},
                      "top_countries": {"function": top_countries,
                                        "display":
                                            "top_countries <num_countries>"},
                      "ships_by_types": {"function": ships_by_types,
                                         "display": "ships_by_types"},
                      "search_ship": {"function": search_ship,
                                      "display": "search_ship"}
                      }


def main():
    """Run the Ships CLI."""
    show_menu()
    while True:
        command, num_countries = get_command()
        AVAILABLE_COMMANDS[command]["function"](num_countries)


if __name__ == "__main__":
    main()
