import time, sys

# Lista znaków tworzących efekt obrotu
chars = ['|', '/', '-', '\\']

print("Ładowanie... ", end="")

try:
    while True:
        for char in chars:
            # \r wraca na początek linii, \b cofa o jeden znak
            sys.stdout.write(f'\b{char}')
            sys.stdout.flush()
            time.sleep(0.1)
except KeyboardInterrupt:
    print("\nPrzerwano.")