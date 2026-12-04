
menu = {
    "pizza": (12.50, 15),
    "soep": (6.00, 10),
    "pasta": (11.00, 20),
    "salade": (8.50, 5),
    "ijs": (4.50, 2)
}


def toon_menu():
    print("\n--- MENU ---")

    for gerecht, gegevens in menu.items():
        prijs = gegevens[0]
        bereidingstijd = gegevens[1]

        print(f"{gerecht.capitalize():15} €{prijs:.2f} | {bereidingstijd} minuten")


def doe_bestelling():
    gerecht = input("Wat wilt u bestellen? ").lower()

    if gerecht in menu:
        prijs = menu[gerecht][0]
        bereidingstijd = menu[gerecht][1]

        print(f"{gerecht.capitalize()} besteld!")
        print(f"Prijs: €{prijs:.2f}")
        print(f"Bereidingstijd: {bereidingstijd} minuten")
    else:
        print("Dit gerecht staat niet op het menu.")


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
        print("Bedankt voor uw bezoek!")
        break

    else:
        print("Ongeldige invoer.")
