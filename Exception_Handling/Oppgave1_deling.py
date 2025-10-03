# Oppgave1_deling.py
# Oppgave 1: Del to tall og håndter ZeroDivisionError

tall1 = input("Skriv inn første tall: ")
tall2 = input("Skriv inn andre tall: ")

try:
    resultat = int(tall1) / int(tall2)
    print(f"Resultatet av {tall1} / {tall2} = {resultat}")

except ZeroDivisionError:
    print("Feil: Du kan ikke dele med null.")

except ValueError:
    print("Feil: Vennligst skriv inn gyldige tall.")
