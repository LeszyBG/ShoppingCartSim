import os
from csvHandler import csvHandler 
from showList import showListIter
from sorter import sorter
from clientList import clientList
csvHand = csvHandler()
shList = showListIter()
sort = sorter()
cL = clientList()

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def wait_and_clear():
    input("\nNaciśnij Enter, aby wrócić do menu...")
    clear_screen()

def menu():
    while True:
        print("\tProgram symulujący listę zakupową")
        print('''Oto operacje które można wykonać: 
        1 - Wyświetl listę dostępnych produktów
        2 - Wejdź w tryb sortowania i filtracji
        3 - Dodaj produkt do listy zakupów
        4 - Usuń produkt z listy zakupów
        5 - Wyświetl listę zakupów
        6 - Zapisz listę zakupów
        7 - Wyjdź z programu
        ''')
        choice = int(input("? "))
        match choice:
            case 1:
                shList.showAll()
                wait_and_clear()
                continue
            case 2:
                print("\tMożliwość sortowania i filtracji:")
                print("1 - Filtracja przez kategorię")
                print("2 - Sortowanie przez cenę")
                choice2 = int(input("? "))
                match choice2:
                    case 1:
                        cat = input("Wybierz kategorię: ")
                        sort.filtrByCat(cat)
                        wait_and_clear()
                        continue
                    case 2:
                        sor = input("Sortowanie rosnąco(r)/malejąco(m): ")
                        sort.sortByVal(sor)
                        wait_and_clear()
                        continue
            case 3:
                toAdd = input("Podaj nazwe produktu do dodania(wpisz kon aby zakonczyc): ")
                quant = int(input("Podaj ilość do dodania: "))
                while toAdd.lower() != "kon":
                    cL.addTo(toAdd,quant)
                    toAdd = input("Podaj nazwe produktu do dodania(wpisz kon aby zakonczyc): ")
                    if toAdd != "kon":
                        quant = int(input("Podaj ilość do dodania: "))
                wait_and_clear()
                continue
            case 4:
                toRem = int(input("Podaj indeks produktu w twojej liscie(wpisz -1 aby zakonczyc): "))
                quant = int(input("Podaj ilosc do usuniecia: "))
                while toRem != -1:
                    cL.remFrom(toRem,quant)
                    toRem = int(input("Podaj indeks produktu w twojej liscie(wpisz -1 aby zakonczyc): "))
                    if toRem != -1:
                        quant = int(input("Podaj ilosc do usuniecia: "))
                wait_and_clear()
                continue
            case 5:
                cL.print()
                wait_and_clear()
                continue
            case 6:
                cL.writer()
                print("Twoja lista zostala zapisana!")
                wait_and_clear()
                continue
                

            case 7:
                print("Dziękuję za skorzystanie z programu!")
                break
            case _:
                print("Nie ma takiej opcji")


            

def main():
    menu()
main()
