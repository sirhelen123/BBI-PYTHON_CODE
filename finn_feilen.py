

def main():
    a = 7
    b = 2
    divisor = 4

    produkt = a * b
    resultat = produkt // divisor   

    print(f"Produktet av {a} og {b} er: {produkt}")
    print(f"Resultatet etter deling med {divisor} er: {resultat}")

    rot = math.sqrt(produkt)  
    print(f"Kvadratroten av produktet er: {rot}")

if __name__ == "__main__":
    main()
