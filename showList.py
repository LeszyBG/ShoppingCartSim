from csvHandler import csvHandler as csvHand
from decorators import printer
class showListIter():
    def __init__(self):
        self.showData = csvHand()
    @printer
    def showAll(self):
        return self.showData.data
    '''
    def __init__(self):
        self.showData = csvHand()
        self.start = 0
        self.end = len(self.showData.data)
    def __iter__(self):
        return self
    def __next__(self):
        if(self.start >= self.end):
            raise StopIteration
        self.current = self.showData.data[self.start]
        self.start+=1
        return self.current
    '''

