# Oppgave6_ord_frekvens.py
# Oppgave 6: Tell forekomst av et spesifikt ord i en fil

filnavn = input("Skriv inn filnavn: ")
ord_soke = input("Skriv inn ordet som skal telles: ")

try:
    with open(filnavn, "r", encoding="utf-8") as f:
        innhold = f.read()
        ord_liste = innhold.split()
        antall = ord_liste.count(ord_soke)

    print(f"Ordet '{ord_soke}' forekommer {antall} ganger i {filnavn}.")

except FileNotFoundError:
    print(f"Filen {filnavn} finnes ikke.")
