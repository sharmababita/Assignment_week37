# Oppgave2_innspill.py
# Oppgave 2: Bruker skriver fem setninger og lagrer i fil

setninger = []
for i in range(5):
    s = input(f"Skriv setning {i+1}: ")
    setninger.append(s)

# Lagre setningene i fil
with open("innspill.txt", "w", encoding="utf-8") as f:
    for s in setninger:
        f.write(s + "\n")

# Les filen og skriv ut innholdet
with open("innspill.txt", "r", encoding="utf-8") as f:
    innhold = f.read()
    print("\nInnhold i innspill.txt:")
    print(innhold)
