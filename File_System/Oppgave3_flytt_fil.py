# Oppgave3_flytt_fil.py
# Oppgave 3: Flytt fil til mappe "arkiv" hvis den ikke allerede finnes der

import os
import shutil

# Spør brukeren om filnavn
filnavn = input("Skriv inn filnavn som skal flyttes: ")

# Opprett arkiv-mappen hvis den ikke finnes
arkiv_mappe = "arkiv"
os.makedirs(arkiv_mappe, exist_ok=True)

# Sjekk om filen finnes
if os.path.exists(filnavn):
    destinasjon = os.path.join(arkiv_mappe, os.path.basename(filnavn))
    
    if os.path.exists(destinasjon):
        print(f"Filen {filnavn} finnes allerede i arkiv-mappen.")
    else:
        shutil.move(filnavn, destinasjon)
        print(f"Filen {filnavn} er flyttet til {arkiv_mappe}.")
else:
    print(f"Filen {filnavn} finnes ikke i gjeldende mappe.")
