import functools
def printer(orig_func):
    @functools.wraps(orig_func)
    def wrapper_func(self,*args,**kwargs):
        data = orig_func(self,*args,**kwargs)
        seen = set()
        categories = [ke for key,value in data.items() for ke,val in value.items() if not(ke in seen or seen.add(ke))] 
        print(f'\t{categories[0]:10} {categories[1]:10} {categories[2]:10} {categories[3]:10} {categories[4]:10}')
        print("------------------------------------------------------------------")
        for ind,obj in data.items():
            print(f'\t{obj[categories[0]][::]:20} | {obj[categories[1]][::]:20} | {obj[categories[2]][::]:20} | {obj[categories[3]][::]:20} | {obj[categories[4]]:20}')
        return data
    return wrapper_func
def cliPrinter(orig_func):
    @functools.wraps(orig_func)
    def wrapper_func(self,*args,**kwargs):
        data = orig_func(self,*args,**kwargs)
        seen = set()
        if len(data) != 0:
            categories = [ke for key,value in data.items() for ke,val in value.items() if not(ke in seen or seen.add(ke))] 
            print(f'\t{categories[0]:10} {categories[1]:10} {categories[5]:10} {categories[4]:10}')
            print("------------------------------------------------------------------")
            for ind,obj in data.items():
                print(f'\t{obj[categories[0]][::]:20} | {obj[categories[1]][::]:20} | {obj[categories[5]]:20} | {round(float(obj[categories[4]])*obj[categories[5]],2):20}')
        else:
            print("Lista zakupow pusta!")
        return data
    return wrapper_func

