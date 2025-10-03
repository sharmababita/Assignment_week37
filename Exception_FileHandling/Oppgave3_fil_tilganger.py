# Oppgave3_fil_tilganger.py
# Oppgave 3: Håndtere FileNotFoundError og PermissionError

filnavn = input("Skriv inn filnavn: ")

try:
    with open(filnavn, "r", encoding="utf-8") as f:
        print(f"Innhold i filen {filnavn}:")
        print(f.read())

except FileNotFoundError:
    print(f"Filen {filnavn} finnes ikke.")

except PermissionError:
    print(f"Du har ikke tilgang til å åpne filen {filnavn}.")
