# Oppgave6_flere_except.py
# Oppgave 6: Flere except-blokker for forskjellige typer unntak

filnavn = input("Skriv inn filnavn: ")

try:
    with open(filnavn, "r", encoding="utf-8") as f:
        innhold = f.read()
        print("Innhold i filen:")
        print(innhold)

except FileNotFoundError:
    print("Filen finnes ikke.")

except IsADirectoryError:
    print("Dette er en mappe, ikke en fil.")

except PermissionError:
    print("Du har ikke tilgang til å lese filen.")

except Exception as e:
    print(f"En uventet feil oppstod: {e}")
