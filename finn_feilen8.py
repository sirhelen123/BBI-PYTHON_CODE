
def feilfunksjon():
    peker = None   

    peker[0] = 42  

    print("Adressen:", id(peker))
    print("Verdien på adressen:", peker[0])




if __name__ == "__main__":
    feilfunksjon()
