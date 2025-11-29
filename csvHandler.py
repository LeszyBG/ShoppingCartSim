import csv
import re
import os
from decorators import printer
class csvHandler:
    def __init__(self):
         self.rootdir = os.path.dirname(os.path.realpath(__file__))
         self.fileToLookInto = re.compile(r'\w+.csv') 
         self.data = {}
         self.ExactFile()
         self.csvOpener()
    def ExactFile(self):
        for root,dirs,files in os.walk(self.rootdir):
            for file in files:
                if self.fileToLookInto.match(file):
                    self.ExFile = file
        return self.ExFile
    def csvOpener(self):
        with open(f'{self.ExFile}','r') as csv_file:
            self.csv_read = csv.DictReader(csv_file)
            for i,line in enumerate(self.csv_read):
                self.data[i] = line
        return self.data

    #def sortByCategory(self,category):
        #self.category = category.upper()
        #for index,obj in self.data.items():
            #for key,value in obj.items():
                #if obj['KATEGORIA'] and value == f'{self.category}':
                    #print(obj)
#returnedData = csvOpener()
'''
for index,obj in returnedData.items():
    for key,value in obj.items():
        if obj['KATEGORIA'] and value == 'KOSMETYKI':
            print(obj)
            '''
#csv1 = csvHandler()
#csv1.ExactFile()
#print(csvHandler1.ExactFile())
#print(csvHandler1.csvOpener())
#SortCat = str(input("Podaj Kategorię: "))
#print(csvHandler1.csvOpener())
#csvHandler1.sortByCategory(SortCat)
