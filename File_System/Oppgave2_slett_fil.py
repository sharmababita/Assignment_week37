# Oppgave2_slett_fil.py
# Oppgave 2: Slett fil hvis den finnes, vis melding hvis ikke

import os

filnavn = input("Skriv inn filnavn som skal slettes: ")

if os.path.exists(filnavn):
    os.remove(filnavn)
    print(f"Filen {filnavn} ble slettet.")
else:
    print(f"Filen {filnavn} finnes ikke.")
