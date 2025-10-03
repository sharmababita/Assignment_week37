# Oppgave2_les_fil.py
# Oppgave 2: Les fil fra bruker med try-except for feil

filnavn = input("Skriv inn filnavn: ")

try:
    with open(filnavn, "r", encoding="utf-8") as f:
        innhold = f.read()
        print("Innhold i filen:")
        print(innhold)

except FileNotFoundError:
    print(f"Filen {filnavn} finnes ikke.")

except Exception as e:
    print(f"Det oppstod en feil: {e}")
