# Oppgave4_finally.py
# Oppgave 4: Les fil og bruk finally for å alltid lukke filen

filnavn = input("Skriv inn filnavn: ")

f = None
try:
    f = open(filnavn, "r", encoding="utf-8")
    innhold = f.read()
    print("Innhold i filen:")
    print(innhold)

except FileNotFoundError:
    print(f"Filen {filnavn} finnes ikke.")

except Exception as e:
    print(f"Det oppstod en feil: {e}")

finally:
    if f:
        f.close()
        print("Filen er lukket uansett hva som skjedde.")
