import time
import sys

def kitt_scanner(szerokosc=40, szybkosc=0.04):
    """
    Symuluje ruchome światło skanera KITT/Cylon.
    `szerokosc` określa szerokość paska skanera.
    """
    # Znaki reprezentujące "światło" (4 znaki '=')
    swiatlo = '===='
    dlugosc_swiatla = len(swiatlo)
    
    # Całkowita szerokość pola (musimy odjąć długość światła, żeby nie wyszło za ramkę)
    max_przesuniecie = szerokosc - dlugosc_swiatla

    print("✨ KITT/Cylon Scanner Active ✨")
    print(" (Naciśnij Ctrl+C, aby wyłączyć)\n")
    time.sleep(1)

    try:
        while True:
            # Pętla 1: Ruch w PRAWO
            for i in range(max_przesuniecie + 1):
                # Budujemy linię: spacje + światło
                # end='' i \r sprawiają, że nadpisujemy tę samą linię
                print(f'\r{" " * i}{swiatlo}', end='', flush=True)
                time.sleep(szybkosc)
            
            # Pętla 2: Ruch w LEWO
            # Zaczynamy od max_przesuniecie - 1, żeby nie powtarzać ostatniej klatki
            for i in range(max_przesuniecie - 1, 0, -1):
                print(f'\r{" " * i}{swiatlo}', end='', flush=True)
                time.sleep(szybkosc)
                
    except KeyboardInterrupt:
        # Pamiętamy o wyczyszczeniu linii na koniec
        print(f'\r{" " * szerokosc}', end='')
        print("\n\nSkaner wyłączony.")

if __name__ == "__main__":
    # Możesz zmienić szerokość pola lub prędkość
    # Mniejsza wartość `szybkosc` = szybszy ruch
    kitt_scanner(szerokosc=50, szybkosc=0.03)