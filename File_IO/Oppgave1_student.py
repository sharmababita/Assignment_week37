# Oppgave1_student.py
# Lag fil med fem studentnavn og skriv ut innholdet

# Lag filen og skriv navnene
with open("student.txt", "w", encoding="utf-8") as f:
    studenter = ["Anna", "Bjørn", "Carl", "Dina", "Emil"]
    for navn in studenter:
        f.write(navn + "\n")

# Les filen og skriv ut innholdet
with open("student.txt", "r", encoding="utf-8") as f:
    innhold = f.read()
    print("Innhold i student.txt:\n", innhold)
