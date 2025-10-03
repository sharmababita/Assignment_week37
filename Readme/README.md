# Assignments Week 37 – File_IO

Dette prosjektet inneholder oppgaver for Uke 37 om filbehandling i Python.  
Hver oppgave er løst i en egen fil under mappen `File_IO`.

---

## Oppgave 1 – Opprett fil med studentnavn
**Fil:** `Oppgave1_student.py`  
- Oppretter filen `student.txt` med fem studentnavn.  
- Leser innholdet og skriver det ut i konsollen.  

## Oppgave 2 – Bruker skriver fem setninger
**Fil:** `Oppgave2_innspill.py`  
- Bruker skriver fem setninger som lagres i `innspill.txt`.  
- Filen leses og innholdet skrives ut.  

## Oppgave 3 – Les CSV-fil med produkter
**Fil:** `Oppgave3_csv.py`  
- Leser CSV-fil (`produkter.csv`) med kolonnene Navn, Pris, Antall.  
- Viser informasjonen i tabellformat.  

## Oppgave 4 – Tell antall ord i fil
**Fil:** `Oppgave4_ord_teller.py`  
- Leser innholdet i en fil spesifisert av brukeren.  
- Teller antall ord og viser resultatet.  

## Oppgave 5 – Legg til sitat i fil
**Fil:** `Oppgave5_quotes.py`  
- Bruker legger til et sitat i filen `quotes.txt` uten å overskrive eksisterende innhold.  

## Oppgave 6 – Tell forekomst av spesifikt ord
**Fil:** `Oppgave6_ord_frekvens.py`  
- Bruker spesifiserer filnavn og ord.  
- Programmet teller hvor mange ganger ordet forekommer i filen.



Exception_FileHandling

# Assignments Week 37 – Exception / File Handling

Denne mappen inneholder oppgaver om feilhåndtering med try-except i Python.  
Alle oppgavene er løst med korte, ryddige kodesnutter.

---

## Oppgave 1 – Fil finnes ikke
**Fil:** `Oppgave1_data.py`  
- Prøver å åpne `data.csv`.  
- Hvis filen mangler, vises en melding.  

## Oppgave 2 – Opprett fil hvis den ikke finnes
**Fil:** `Oppgave2_opprett_fil.py`  
- Brukeren skriver inn filnavn.  
- Filen leses hvis den finnes, eller opprettes hvis den mangler.  

## Oppgave 3 – Håndtere FileNotFoundError og PermissionError
**Fil:** `Oppgave3_fil_tilganger.py`  
- Spør brukeren om filnavn.  
- Viser innhold hvis filen finnes.  
- Gir melding ved manglende fil eller tilgangsproblem.  

## Oppgave 4 – Lese fil med generelle feil
**Fil:** `Oppgave4_les_feil.py`  
- Leser fil og håndterer alle typer feil med `Exception`.  
- Viser melding om hva som gikk galt.  

## Oppgave 5 – Skrive til fil med PermissionError
**Fil:** `Oppgave5_skriv_fil.py`  
- Bruker skriver inn filnavn og tekst.  
- Skriver til filen hvis tilgang tillates.  
- Gir melding hvis brukeren ikke har skrivetilgang.

## Oppgave 6 – Lese store filer i deler
**Fil:** `Oppgave6_store_filer.py`  
- Leser store filer linje for linje for å unngå minneproblemer.  
- Håndterer både fil som mangler og andre feil.

---

### Læringsutbytte
- Bruke `try-except` for å håndtere feil.  
- Skille mellom forskjellige unntakstyper (FileNotFoundError, PermissionError, generelle feil).  
- Håndtere store filer uten å bruke for mye minne.  
- Opprette filer dynamisk ved behov.
# Assignments Week 37 – File System

Denne mappen inneholder oppgaver om fil- og mappestruktur i Python.  
Alle oppgavene er løst med korte, ryddige kodesnutter.

---

## Oppgave 1 – Opprett mappe og filer
**Fil:** `Oppgave1_prosjektfiler.py`  
- Oppretter mappe `prosjektfiler`.  
- Lager tre filer med testdata i mappen.

## Oppgave 2 – Slett fil hvis den finnes
**Fil:** `Oppgave2_slett_fil.py`  
- Sletter filen hvis den finnes.  
- Viser melding hvis filen ikke finnes.

## Oppgave 3 – Flytt fil til arkiv-mappe
**Fil:** `Oppgave3_flytt_fil.py`  
- Oppretter mappe `arkiv` hvis den ikke finnes.  
- Flytter fil til arkiv-mappen, gir beskjed hvis filen allerede finnes der.

## Oppgave 4 – Slett alle .tmp-filer
**Fil:** `Oppgave4_slett_tmp.py`  
- Finner alle `.tmp`-filer i en spesifisert mappe.  
- Spør om bekreftelse før sletting.  

## Oppgave 5 – Opprett backup-mappe og kopier fil
**Fil:** `Oppgave5_backup.py`  
- Sjekker om backup-mappen finnes, oppretter hvis ikke.  
- Kopierer fil til backup-mappen, gir beskjed hvis filen ikke finnes.

## Oppgave 6 – Tell filer og mapper
**Fil:** `Oppgave6_telle_innhold.py`  
- Teller antall filer og undermapper i en spesifisert mappe.  
- Viser resultatet til brukeren.


# Assignments Week 37 – Exception Handling

Denne mappen inneholder oppgaver om feilhåndtering i Python.  
Alle oppgavene bruker try-except for å håndtere ulike typer feil.

---

## Oppgave 1 – Del to tall
**Fil:** `Oppgave1_deling.py`  
- Leser to tall fra bruker.  
- Håndterer `ZeroDivisionError` og `ValueError`.

## Oppgave 2 – Les fil med try-except
**Fil:** `Oppgave2_les_fil.py`  
- Leser filnavn fra bruker.  
- Håndterer `FileNotFoundError` og generelle feil.

## Oppgave 3 – Flere unntak
**Fil:** `Oppgave3_flere_unntak.py`  
- Leser et tall og deler 10 på tallet.  
- Håndterer `ZeroDivisionError`, `ValueError` og andre uventede feil.

## Oppgave 4 – Bruk av finally
**Fil:** `Oppgave4_finally.py`  
- Leser en fil.  
- Bruker `finally` for å alltid lukke filen, uansett om feil oppstod.

## Oppgave 5 – Skrive til fil med PermissionError
**Fil:** `Oppgave5_permission.py`  
- Skriver tekst til fil.  
- Håndterer `PermissionError` hvis brukeren ikke har skrivetilgang.

## Oppgave 6 – Flere except-blokker
**Fil:** `Oppgave6_flere_except.py`  
- Leser fil og håndterer flere spesifikke feil:
  - `FileNotFoundError`  
  - `IsADirectoryError`  
  - `PermissionError`  
  - Andre uventede feil

---

### Læringsutbytte
- Bruke try-except for å håndtere feil sikkert.  
- Håndtere spesifikke og generelle unntak.  
- Bruke finally for å alltid lukke filer.  
- Gi brukeren tydelige feilmeldinger.
