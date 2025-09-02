
def summer_liste(tall_liste):
    for tall in tall_liste:
        sum += tall
    return sum


def main():
    tall_liste = [1, 2, 3, 4, 5]
    resultat = summer_liste(tall_liste)
    print("Summen av listen er:", resultat)


if __name__ == "__main__":
    main()