
class NetList():

    def __init__(self):
        self.components = dict()
        self.nets = dict()

    def __getitem__(self, refdes):
        return self.components[refdes]


class Component():

    def __init__(self, refdes):
        self.refdes = refdes
        self.pins = []

    def __str__(self):
        return self.refdes
    
    def __repr__(self):
        return self.refdes

    def set_pin(self, pin):
        
        if pin.num > len(self.pins):
            for i in range(pin.num - len(self.pins)):
                self.pins.append(Pin())
                
        self.pins[pin.num-1] = pin
            

class Pin():

    def __init__(self):
        self.parent: Component
        self.parent_refdes: str
        self.num: int
        self.net: Net
        self.name = ''

    def __str__(self):
        return self.name
    
    def __repr__(self):
        return f'{self.parent}[{self.name}]'


class Net():

    def __init__(self, name):
        self.name = name
        self.pins = []

    def __str__(self):
        return self.name
    
    def __repr__(self):
        return self.name
