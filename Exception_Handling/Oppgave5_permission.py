# Oppgave5_permission.py
# Oppgave 5: Prøv å skrive til en fil, håndter PermissionError

filnavn = input("Skriv inn filnavn som skal skrives til: ")
tekst = input("Skriv inn teksten som skal lagres: ")

try:
    with open(filnavn, "w", encoding="utf-8") as f:
        f.write(tekst)
        print(f"Teksten er skrevet til filen {filnavn}.")

except PermissionError:
    print(f"Du har ikke tillatelse til å skrive til filen {filnavn}.")
