
def main():
    a = 5.5 
    b = 3     
    c = 2     
    divisor = 4

    produkt = str(a * b * c)
    resultat = produkt // divisor

    
    print("Produktet av %d, %d og %d er: %d" % (a, b, c, produkt))

    print("Resultatet etter deling med %d er: %d" % (divisor, resultat))


if __name__ == "__main__":
    main()
