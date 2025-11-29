from csvHandler import csvHandler as csvHand
from decorators import printer
class sorter:
    def __init__(self):
        self.dataSort = csvHand()
    @printer
    def filtrByCat(self,category):
        self.category = category.upper()
        self.result = {}
        for index,obj in self.dataSort.data.items():
            for key, value in obj.items():
                if obj['KATEGORIA'] and value == f'{self.category}':
                    self.result[index] = obj
        return self.result
    @printer
    def sortByVal(self, how):
        self.how = how.lower()
        self.valSort = self.dataSort.data

        # konwersja cen na float
        for k, v in self.valSort.items():
            v['CENA'] = float(v['CENA'])
            # sortowanie
        if self.how == "r":
            sorted_items = sorted(self.valSort.items(), key=lambda item: item[1]['CENA'])
        elif self.how == "m":
            sorted_items = sorted(self.valSort.items(), key=lambda item: item[1]['CENA'], reverse=True)
        else:
            raise ValueError("how must be 'r' lub 'm'")

        return {k: v for k, v in sorted_items}
    '''def sortByVal(self,how):
        self.how = how.lower()
        self.valSort = self.dataSort.data
        for k,v in self.valSort.items():
            v['CENA'] = float(v['CENA'])
        if self.how == "r":
            self.valSort = sorted(self.valSort.items(),key=lambda item: item[1]['CENA'])
        if self.how == "m":
            self.valSort = sorted(self.valSort.items(), key=lambda item: item[1]['CENA'], reverse=True)
        return self.valSort
        '''
        
        
