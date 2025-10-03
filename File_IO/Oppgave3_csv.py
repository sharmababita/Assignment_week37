# Oppgave3_csv.py
# Oppgave 3: Les CSV med produkter og vis i tabell

import csv

# Eksempel CSV-fil: produkter.csv
# Navn,Pris,Antall
# Eple,5,10
# Banan,3,15
# Appelsin,6,8

filnavn = "produkter.csv"

try:
    with open(filnavn, "r", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)  # Hopper over header
        print(f"{'Produkt':<10} {'Pris':<5} {'Antall':<5}")
        print("-" * 25)
        for rad in reader:
            navn, pris, antall = rad
            print(f"{navn:<10} {pris:<5} {antall:<5}")

except FileNotFoundError:
    print(f"Filen {filnavn} ble ikke funnet.")
