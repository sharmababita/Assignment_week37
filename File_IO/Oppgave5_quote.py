# Oppgave5_quotes.py
# Oppgave 5: Legg til sitat i fil uten å overskrive eksisterende innhold

sitat = input("Skriv inn et sitat: ")

# 'a' = append-modus, legger til uten å overskrive
with open("quotes.txt", "a", encoding="utf-8") as f:
    f.write(sitat + "\n")

print("Sitatet er lagt til i quotes.txt")
