
menu = {
    "pizza": (12.50, 15),
    "soep": (6.00, 10),
    "pasta": (11.00, 20),
    "salade": (8.50, 5),
    "ijs": (4.50, 2)
}

bestelling = []


def toon_menu():
    print("\n--- MENU ---")

    for gerecht, gegevens in menu.items():
        print(f"{gerecht.capitalize():15} €{gegevens[0]:.2f}")


def doe_bestelling():
    gerecht = input("Wat wilt u bestellen? ").lower()

    if gerecht in menu:
        bestelling.append(gerecht)

        print(f"{gerecht.capitalize()} besteld!")
        print(f"Prijs: €{menu[gerecht][0]:.2f}")
        print(f"Bereidingstijd: {menu[gerecht][1]} minuten")
    else:
        print("Dit gerecht staat niet op het menu.")


def rond_bestelling_af():
    totaal = 0

    print("\n--- UW BESTELLING ---")

    if len(bestelling) == 0:
        print("U heeft niets besteld.")

    for gerecht in bestelling:
        prijs = menu[gerecht][0]
        print(f"{gerecht.capitalize()} - €{prijs:.2f}")
        totaal += prijs

    print("--------------------")
    print(f"Totaalbedrag: €{totaal:.2f}")
    print("Bedankt voor uw bestelling!")


print("Welkom bij Zaid's Restaurant!")

while True:
    print("\n--- HOOFDMENU ---")
    print("1 - Toon het menu")
    print("2 - Doe een bestelling")
    print("3 - Rond de bestelling af")

    keuze = input("Maak uw keuze: ")

    if keuze == "1":
        toon_menu()

    elif keuze == "2":
        doe_bestelling()

    elif keuze == "3":
        rond_bestelling_af()
        break

    else:
        print("Ongeldige invoer.")
