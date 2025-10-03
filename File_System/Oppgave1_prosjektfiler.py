# Oppgave1_prosjektfiler.py
# Oppgave 1: Opprett mappe prosjektfiler og tre filer med testdata

import os

# Opprett mappe
mappe_navn = "prosjektfiler"
os.makedirs(mappe_navn, exist_ok=True)

# Lag tre filer med testdata
for i in range(1, 4):
    filnavn = os.path.join(mappe_navn, f"fil{i}.txt")
    with open(filnavn, "w", encoding="utf-8") as f:
        f.write(f"Dette er testdata i {filnavn}")

print(f"Mappe '{mappe_navn}' og tre filer er opprettet med testdata.")
