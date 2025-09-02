
# bruk gdb til å finne feil
# kjør med:
#   gdb --args python3 program.py
# i gdb:
#   break <linj nummer der det er print>
#   run
#   next
#   p teller
#   next
#   p teller
#   next
#   p teller
#   ...
#   ...
#   ...
#   ...
#   ...




def main():
    teller = 0
    while teller < 5:
        print("Teller:", teller)

if __name__ == "__main__":
    main()