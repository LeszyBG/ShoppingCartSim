from csvHandler import csvHandler as csvHand
from decorators import cliPrinter
class clientList():
    def __init__(self):
        self.cList = {}
        self.csv = csvHand().data.items()
        self.counter = 0
        #print(self.csv)
        #self.data = [value for key,value in self.csv]
    def addTo(self,name,quantity):
        for i,obj in self.csv:
            if name == obj['NAZWA'][::]:
                item = obj.copy()
                item['ilosc'] = quantity
                self.cList[self.counter] = item
                self.counter += 1
        return self.cList
    def remFrom(self,per,quantity):
        if per not in self.cList:
            print("Nie znaleziono produktu o takim kluczu.")
            return self.cList

        obj = self.cList[per]
        if quantity < obj.get('ilosc', 0):
            obj['ilosc'] -= quantity
        elif quantity == obj.get('ilosc', 0):
            self.cList.pop(per)
        else:
            print('Zadeklarowana ilość do usunięcia przekracza ilość w koszyku')

        '''for i,obj in self.cList.items():
            if i == per:
                if quantity < obj['ilosc']:
                    obj['ilosc'] = obj['ilosc']-quantity
                elif quantity == obj['ilosc']:
                    self.cList.pop(i,None)
                else:
                    print('Zadeklarowana ilość do usunięcia przekracza ilość w koszyku')
        '''
        return self.cList
    @cliPrinter
    def print(self):
        return self.cList
    def writer(self):
        with open("ListaZakupow.txt","wt") as f:
            f.write("INDEKS NAZWA ILOSC CENA\n")
            for i,obj in self.cList.items():
                f.write(f'{i} - {obj["NAZWA"]} {obj["ilosc"]}{"kg" if bool(obj["KG"]) else "szt"}  {float(obj["CENA"])*obj["ilosc"]}zl\n')

