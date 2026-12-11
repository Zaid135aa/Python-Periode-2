
def menu():
    print("SCHOOLFEEST")
    print("1. Registreer aanmeldingen")
    print("2. Bekijk aanmeldingen")
    print("3. Voeg nummer toe")
    print("4. Bekijk playlist")
    print("5. Verwerk betaling")
    print("6. Verwerk aanwezigheid")
    print("7. Bekijk status")
    print("8. Stoppen")


def aanmelden(aanmeldingen, status):
    namen = input("Geef namen: ")
    namen = namen.split(",")

    for naam in namen:
        naam = naam.strip()

        if naam not in aanmeldingen:
            aanmeldingen.add(naam)
            status[naam] = (False, False)
            print(naam, "is aangemeld")
        else:
            print(naam, "is al aangemeld")


def bekijk_aanmeldingen(aanmeldingen):
    for naam in aanmeldingen:
        print(naam)


def voeg_nummer_toe(playlist):
    titel = input("Titel: ")
    artiest = input("Artiest: ")

    playlist.append((artiest, titel))


def bekijk_playlist(playlist):
    for nummer in playlist:
        print(nummer)


def betaling(aanmeldingen, status):
    naam = input("Wie heeft betaald? ")

    if naam in aanmeldingen:
        betaald, aanwezig = status[naam]
        status[naam] = (True, aanwezig)
        print("Betaling verwerkt")
    else:
        print("Persoon is niet aangemeld")


def aanwezigheid(aanmeldingen, status):
    naam = input("Wie is aangekomen? ")

    if naam in aanmeldingen:
        betaald, aanwezig = status[naam]
        status[naam] = (betaald, True)
        print("Aanwezigheid verwerkt")
    else:
        print("Persoon is niet aangemeld")


def bekijk_status(aanmeldingen, status):
    naam = input("Van wie wil je de status zien? ")

    if naam in aanmeldingen:
        betaald, aanwezig = status[naam]

        print("Aangemeld: Ja")
        print("Betaald:", betaald)
        print("Aanwezig:", aanwezig)
    else:
        print("Niet aangemeld")


aanmeldingen = set()
playlist = []
status = {}

while True:
    menu()
    keuze = input("Maak een keuze: ")

    match keuze:
        case "1":
            aanmelden(aanmeldingen, status)
        case "2":
            bekijk_aanmeldingen(aanmeldingen)
        case "3":
            voeg_nummer_toe(playlist)
        case "4":
            bekijk_playlist(playlist)
        case "5":
            betaling(aanmeldingen, status)
        case "6":
            aanwezigheid(aanmeldingen, status)
        case "7":
            bekijk_status(aanmeldingen, status)
        case "8":
            print("Programma afgesloten")
            break
        case _:
            print("Ongeldige keuze")
