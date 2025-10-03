# Oppgave6_store_filer.py
# Oppgave 6: Leser store filer i deler for å unngå minneproblemer

filnavn = input("Skriv inn filnavn: ")

try:
    with open(filnavn, "r", encoding="utf-8") as f:
        print(f"Innhold i filen {filnavn}:")
        while True:
            linje = f.readline()  # Leser filen linje for linje
            if not linje:
                break
            print(linje.strip())  # Fjern ekstra linjeskift før utskrift

except FileNotFoundError:
    print(f"Filen {filnavn} finnes ikke.")

except Exception as e:
    print(f"Det oppstod en feil: {e}")
