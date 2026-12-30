# Titanic

Command line interface for exploring ship data exported from MarineTraffic.
Graded Codio project from my training at MSIT (Master School Institute of Technology).

## Commands

| Command | Description |
| --- | --- |
| `help` | Lists the available commands |
| `show_countries` | Lists all countries of the ships, without duplicates, sorted alphabetically |
| `top_countries <num_countries>` | Lists the countries with the most ships, with the number of ships |
| `ships_by_types` | Shows how many ships there are of each type |
| `search_ship` | Searches ships by name (case insensitive, partial match) |

## Data

The program reads `ships_data.json` from the project folder. The file is course material and not included in this
repository.

## Run

Place `ships_data.json` (from the course) next to `titanic.py`, then:

```bash
uv sync
uv run titanic.py
```
