# Oppgave4_les_feil.py
# Oppgave 4: Håndtere feil når en fil er ødelagt eller ikke kan åpnes

filnavn = input("Skriv inn filnavn: ")

try:
    with open(filnavn, "r", encoding="utf-8") as f:
        innhold = f.read()
        print("Filinnhold:")
        print(innhold)

except Exception as e:
    print(f"Det oppstod en feil ved lesing av filen {filnavn}: {e}")
