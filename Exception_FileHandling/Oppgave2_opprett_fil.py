# Oppgave2_opprett_fil.py
# Oppgave 2: Spør brukeren om filnavn og opprett fil hvis den ikke finnes

filnavn = input("Skriv inn filnavn: ")

try:
    with open(filnavn, "r", encoding="utf-8") as f:
        print(f"Filen {filnavn} finnes allerede.")
        innhold = f.read()
        print("Innhold i filen:")
        print(innhold)

except FileNotFoundError:
    with open(filnavn, "w", encoding="utf-8") as f:
        print(f"Filen {filnavn} ble opprettet som ny fil.")
