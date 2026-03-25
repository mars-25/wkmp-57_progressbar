import time

def kitt_scanner_fixed(szerokosc=40, szybkosc=0.04):
    swiatlo = '===='
    # Rezerwujemy stałe miejsce, np. szerokosc + margines na czyszczenie
    pole_robocze = szerokosc + 10 

    try:
        while True:
            # Ruch w PRAWO
            for i in range(szerokosc):
                linia = " " * i + swiatlo
                # :<{pole_robocze} wymusza stałą długość linii i czyści "śmieci"
                print(f'\r{linia:<{pole_robocze}}', end='', flush=True)
                time.sleep(szybkosc)
            
            # Ruch w LEWO
            for i in range(szerokosc, 0, -1):
                linia = " " * i + swiatlo
                # Tutaj spacje po prawej stronie (dzięki :<) wymażą stare '='
                print(f'\r{linia:<{pole_robocze}}', end='', flush=True)
                time.sleep(szybkosc)
                
    except KeyboardInterrupt:
        print(f'\r{" " * pole_robocze}\nPrzerwano.')

if __name__ == "__main__":
    kitt_scanner_fixed()