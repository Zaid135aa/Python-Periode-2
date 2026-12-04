
menu = {
    "pizza": (12.50, 15),
    "soep": (6.00, 10),
    "pasta": (11.00, 20),
    "salade": (8.50, 5),
    "ijs": (4.50, 2)
}

bestelling = {}

uitverkocht = {"soep", "ijs"}


def toon_menu():
    print("\n--- MENU ---")

    for gerecht, gegevens in menu.items():
        prijs = gegevens[0]

        if gerecht in uitverkocht:
            print(f"{gerecht.capitalize():15} €{prijs:.2f} | UITVERKOCHT")
        else:
            print(f"{gerecht.capitalize():15} €{prijs:.2f}")


def doe_bestelling():
    gerecht = input("Wat wilt u bestellen? ").lower()

    if gerecht not in menu:
        print("Dit gerecht staat niet op het menu.")

    elif gerecht in uitverkocht:
        print(f"Sorry, {gerecht} is momenteel uitverkocht.")

    else:
        try:
            aantal = int(input("Hoeveel porties wilt u? "))

            if aantal <= 0:
                print("Voer een aantal groter dan 0 in.")
                return

            if gerecht in bestelling:
                bestelling[gerecht] += aantal
            else:
                bestelling[gerecht] = aantal

            print(f"{aantal}x {gerecht} besteld!")
            print(f"Bereidingstijd: {menu[gerecht][1]} minuten")

        except ValueError:
            print("Voer een geldig aantal in.")


def toon_bestelling():
    totaal = 0

    print("\n--- UW BESTELLING ---")

    if len(bestelling) == 0:
        print("U heeft nog niets besteld.")

    for gerecht, aantal in bestelling.items():
        prijs = menu[gerecht][0]
        subtotaal = prijs * aantal

        print(f"{aantal}x {gerecht} - €{subtotaal:.2f}")
        totaal += subtotaal

    print("--------------------")
    print(f"Totaalbedrag: €{totaal:.2f}")


def rond_bestelling_af():
    toon_bestelling()
    print("Bedankt voor uw bestelling!")


print("Welkom bij Zaid's Restaurant!")

while True:
    print("\n--- HOOFDMENU ---")
    print("1 - Toon het menu")
    print("2 - Doe een bestelling")
    print("3 - Rond de bestelling af")
    print("4 - Toon bestelling tot nu toe")

    keuze = input("Maak uw keuze: ")

    if keuze == "1":
        toon_menu()

    elif keuze == "2":
        doe_bestelling()

    elif keuze == "3":
        rond_bestelling_af()
        break

    elif keuze == "4":
        toon_bestelling()

    else:
        print("Ongeldige invoer.")
