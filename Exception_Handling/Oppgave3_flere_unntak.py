# Oppgave3_flere_unntak.py
# Oppgave 3: Håndtere flere typer unntak

tall = input("Skriv inn et tall: ")

try:
    resultat = 10 / int(tall)
    print(f"10 delt på {tall} = {resultat}")

except ZeroDivisionError:
    print("Feil: Du kan ikke dele med null.")

except ValueError:
    print("Feil: Vennligst skriv inn et gyldig tall.")

except Exception as e:
    print(f"En uventet feil oppstod: {e}")
