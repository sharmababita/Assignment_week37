# Oppgave1_data.py
# Oppgave 1: Prøv å åpne filen data.csv, vis melding hvis filen ikke finnes

filnavn = "data.csv"

try:
    with open(filnavn, "r", encoding="utf-8") as f:
        innhold = f.read()
        print("Filinnhold:")
        print(innhold)

except FileNotFoundError:
    print(f"Filen {filnavn} ble ikke funnet.")
