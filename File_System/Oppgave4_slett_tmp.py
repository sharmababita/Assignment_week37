# Oppgave4_slett_tmp.py
# Oppgave 4: Slett alle .tmp-filer i en spesifisert mappe etter bekreftelse

import os

mappe_navn = input("Skriv inn mappenavn som skal ryddes for .tmp-filer: ")

if os.path.exists(mappe_navn) and os.path.isdir(mappe_navn):
    tmp_filer = [f for f in os.listdir(mappe_navn) if f.endswith(".tmp")]
    
    if not tmp_filer:
        print("Ingen .tmp-filer funnet i mappen.")
    else:
        print("Følgende .tmp-filer vil bli slettet:")
        for f in tmp_filer:
            print(f)
        
        bekreft = input("Er du sikker på at du vil slette disse filene? (ja/nei): ")
        if bekreft.lower() == "ja":
            for f in tmp_filer:
                os.remove(os.path.join(mappe_navn, f))
            print("Alle .tmp-filer er slettet.")
        else:
            print("Sletting avbrutt.")
else:
    print("Mappen finnes ikke.")
