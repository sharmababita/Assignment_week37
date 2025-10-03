# Oppgave4_ord_teller.py
# Oppgave 4: Tell antall ord i fil

filnavn = input("Skriv inn filnavn som skal telles: ")

try:
    with open(filnavn, "r", encoding="utf-8") as f:
        innhold = f.read()
        ord_liste = innhold.split()  # Del innholdet i ord
        antall_ord = len(ord_liste)

    print(f"Antall ord i {filnavn}: {antall_ord}")

except FileNotFoundError:
    print(f"Filen {filnavn} finnes ikke.")
