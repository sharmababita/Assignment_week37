# Oppgave5_backup.py
# Oppgave 5: Sjekk om backup-mappe finnes, opprett og kopier fil hvis nødvendig

import os
import shutil

backup_mappe = "backup"
filnavn = input("Skriv inn filnavn som skal sikkerhetskopieres: ")

# Opprett backup-mappen hvis den ikke finnes
os.makedirs(backup_mappe, exist_ok=True)

# Sjekk om filen finnes
if os.path.exists(filnavn):
    destinasjon = os.path.join(backup_mappe, os.path.basename(filnavn))
    
    shutil.copy(filnavn, destinasjon)
    print(f"Filen {filnavn} er kopiert til backup-mappen.")
else:
    print(f"Filen {filnavn} finnes ikke, ingenting å kopiere.")
