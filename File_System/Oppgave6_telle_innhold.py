# Oppgave6_telle_innhold.py
# Oppgave 6: Tell antall filer og mapper i en spesifisert mappe

import os

mappe_navn = input("Skriv inn mappenavn som skal telles: ")

if os.path.exists(mappe_navn) and os.path.isdir(mappe_navn):
    filer = [f for f in os.listdir(mappe_navn) if os.path.isfile(os.path.join(mappe_navn, f))]
    mapper = [d for d in os.listdir(mappe_navn) if os.path.isdir(os.path.join(mappe_navn, d))]

    print(f"Antall filer i mappen: {len(filer)}")
    print(f"Antall undermapper i mappen: {len(mapper)}")
else:
    print("Mappen finnes ikke.")
