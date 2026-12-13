class Periodic_Table_Error(Exception):
    '''Base class for other exceptions'''
    pass

class Element_Not_Found_Error(Periodic_Table_Error):
    def __init__(self, element, msg = 'not in Periodic Table.'):
        self.element = element
        self.msg = msg
        super().__init__(self.msg)

    def __str__(self):
        return f"Element '{self.element}' {self.msg}"

class Symbol_Not_Found_Error(Periodic_Table_Error):
    def __init__(self, element, msg = 'not in Periodic Table.'):
        self.element = element
        self.msg = msg
        super().__init__(self.msg)

    def __str__(self):
        return f"Symbol '{self.element}' {self.msg}"

class periodic_table:
    elements = ('Hydrogen', 'Helium', 'Lithium', 'Beryllium', 'Boron', 'Carbon', 'Nitrogen', 'Oxygen', 'Flourine', 'Neon', 'Sodium', 'Magnesium', 'Aluminium', 'Silicon', 'Phosphorus', 'Sulphur',
                        'Chlorine','Argon', 'Potassium', 'Calcium', 'Scandium', 'Titanium', 'Vanadium', 'Chromium', 'Manganese', 'Iron', 'Cobalt', 'Nickel', 'Copper', 'Zinc', 'Gallium', 'Germanium', 'Arsenic',
                        ' Selenium', 'Bromine', 'Krypton', 'Rubidium', 'Strontium', 'Yttrium', 'Zirconium', 'Niobium', 'Molybdenum', 'Technetium', 'Ruthenium', 'Rhodium', 'Palladium', 'Silver', 'Cadmium',
                        'Indium', 'Tin','Antimony', 'Tellurium', 'Iodine', 'Xenon', 'Cesium', 'Barium', 'Lanthanum', 'Cerium', 'Praseodymium', 'Neodymium', 'Proethium', 'Samarium', 'Europium', 'Gaolinium',
                        'Terbium','Dysprosium', 'Holmium', 'Erbium', 'Thulium', 'Ytterbium', 'Lutetium', 'Hafnium', 'Tantalum', 'Tungsten', 'Rhenium', 'Osmium', 'Iridium', 'Platinum', 'Gold', 'Mercury', 'Thallium',
                        'Lead', 'Bismuth', 'Polonium', 'Astatine', 'Radon', 'Francium', 'Radium', 'Actinium', 'Thorium', 'Protactinium', 'Uranium', 'Neptunium', 'Plutonium', 'Americium', 'Curium', 'Berkelium',
                        'Californium', 'Einsteinium', 'Fermium', 'Medelevium', 'Nobelium', 'Lawrencium', 'Rutherfordium', 'Dubnium', 'Seaborgium', 'Bohrium', 'Hassium', 'Meitnerium', 'Darmstadtium',
                        'Roentgenium', 'Copernicium', 'Nihonium', 'Flerovium', 'Moscovium', 'Livermorium', 'Tennessine', 'Oganesson')

    symbols = ('H','He','Li','Be','B','C','N','O','F','Ne','Na','Mg','Al','Si','P','S','Cl','Ar','K','Ca','Sc','Ti','V','Cr','Mn','Fe','Co','Ni','Cu','Zn','Ga','Ge','As','Se','Br','Kr','Rb','Sr','Y','Zr','Nb','Mo','Tc',
                        'Ru','Rh','Pd','Ag','Cd','In','Sn','Sb','Te','I','Xe','Cs','Ba','La','Ce','Pr','Nd','Pm','Sm','Eu','Gd','Tb','Dy','Ho','Er','Tm','Yb','Lu','Hf','Ta', 'W','Re','Os','Ir','Pt','Au','Hg','Tl','Pb','Bi','Po','At',
                        'Rn','Fr','Ra','Ac','Th','Pa','U','Np','Pu','Am','Cm','Bk','Cf','Es','Fm','Md','No','Lr','Rf','Db','Sg','Bh','Hs','Mt','Ds','Rg','Cn','Nh','Fl','Mc','Lv','Ts','Og')

    atomic_numbers = tuple([a for a in range(1, len(elements) + 1)])

    electronegativities = (2.2, None, 0.98, 1.57, 2.04, 2.55, 3.04, 3.44, 3.98, None, 0.93, 1.31, 1.61, 1.9, 2.19, 2.58, 3.16, None, 0.82, 1, 1.36, 1.54, 1.63, 1.66, 1.55, 1.83, 1.88, 1.91, 1.9, 1.65, 1.81, 2.01, 2.18, 2.55,
                           2.96, 3, 0.82, 0.95, 1.22, 1.33, 1.6, 2.16, 1.9, 2.2, 2.28, 2.2, 1.93, 1.69, 1.78, 1.96, 2.05, 2.1, 2.66, 2.6, 0.79, 0.89, 1.1, 1.12, 1.13, 1.14, 1.13, 1.17, 1.2, 1.2, 1.22, 1.23, 1.24, 1.24, 1.25, 1.1, 1.27, 1.3, 1.5,
                           2.36, 1.9, 2.2, 2.2, 2.28, 2.54, 2, 1.62, 2.33, 2.02, 2, 2.2, None, 0.7, 0.89, 1.1, 1.3, 1.5, 1.38, 1.36, 1.28, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3, None, None, None, None, None, None, None, None, None, None,
                           None, None, None, None, None, None)

    atomic_masses = (1.0079, 4.0026, 6.941, 9.0122, 10.811, 12.0107, 14.0067, 15.9994, 18.9984, 20.1797, 22.9897, 24.305, 26.9815, 28.0855, 30.9738, 32.0865, 35.453, 39.948, 39.0983, 40.078, 44.9559,
                     47.867, 50.9415, 51.9961, 54.938, 55.845, 58.9332, 58.6934, 63.546, 65.39, 69.723, 72.64, 74.9216, 78.96, 79.904, 83.798, 85.4678, 87.62, 88.906, 91.224, 92.906, 95.94, 98, 101.07, 102.91, 106.42,
                     107.87, 112.411, 114.82, 118.71, 121.76, 127.68, 126.9045, 131.293, 132.91, 137.327, 138.91, 140.12, 140.9077, 144.24, 145, 150.36, 151.964, 187.25, 158.9253, 162.5, 164.9303, 167.259, 168.9342,
                     173.04, 174.967, 178.49, 180.9479, 183.84, 186.207, 190.23, 192.22, 195.08, 196.97, 200.59, 204.3833, 207.2, 208.9804, 209, 210, 222, 223, 226, 227, 232.0381, 231.0359, 238.0289, 237, 244, 243,
                     247, 247, 251, 252, 257, 258, 259, 262, 267, 268, 269, 270, 269, 277, 281, 282, 285, 286, 290, 290, 293, 294, 294)
    
    discoveries = (1776, 1895, 1817, 1797, 1808, 'Ancient', 1772, 1774, 1886, 1898, 1807, 1755, 1825, 1824, 1669, 'Ancient', 1774, 1894, 1807, 1808, 1879, 1791, 1830, 1797, 1774, 'Ancient', 1735, 1751,
             'Ancient', 'Ancient', 1875, 1886, 'Ancient', 1817, 1826, 1898, 1861, 1790, 1794, 1789, 1801, 1781, 1937, 1844, 1803, 1803, 'Ancient', 1817, 1863, 'Ancient', 'Ancient', 1783, 1811, 1898, 1860,
             1808, 1839, 1803, 1885, 1885, 1945, 1879, 1901, 1880, 1843, 1886, 1867, 1842, 1879, 1878, 1907, 1923, 1802, 1783, 1925, 1803, 'Ancient', 1803, 1735, 'Ancient', 1861, 'Ancient', 'Ancient',
             1898, 1940, 1900, 1939, 1898, 1899, 1829, 1913, 1789, 1940, 1940, 1944, 1944, 1949, 1950, 1952, 1952, 1955, 1958, 1961, 1964, 1967, 1974, 1981, 1984, 1982, 1994, 1994, 1996, 2003,
             1998, 2010, 2000, 2010, 2006)

    electronic_configurations = []
    x = 0
    cap = 2
    shells = []

    for atm in atomic_numbers:
        for i in range(1, atm+1):
            if i <= cap:
                x += 1
            else:
                shells.append(x)
                cap += 8
                x = 1
        shells.append(x)
        electronic_configurations.append(shells)
        shells = []
        cap = 2
        x = 0
    electronic_configurations = tuple(electronic_configurations)

    groups = {1 : ('H', 'Li', 'Na', 'K', 'Rb', 'Cs', 'Fr'), 2 : ('Be', 'Mg', 'Ca', 'Sr', 'Ba', 'Ra'),
              3 : ('Sc', 'Y', 'La', 'Ce', 'Pr', 'Nd', 'Pm', 'Sm', 'Eu', 'Gd' ,'Tb', 'Dy', 'Ho', 'Er', 'Tm' ,'Yb', 'Lu', 'Ac' ,'Th', 'Pa', 'U', 'Np', 'Pu', 'Am', 'Cm', 'Bk', 'Cf', 'Es', 'Fm', 'Md', 'No', 'Lr'),
              4 : ('Ti', 'Zr', 'Hf', 'Rf'), 5 : ('V', 'Nb', 'Ta', 'Db'), 6 : ('Cr', 'Mo', 'W', 'Sg'), 7 : ('Mn', 'Tc', 'Re', 'Bh'),
              8 : ('Fe', 'Ru', 'Os', 'Hs'), 9 : ('Co', 'Rh', 'Ir', 'Mt'), 10 : ('Ni', 'Pd', 'Pt', 'Ds'), 11 : ('Cu', 'Ag', 'Au', 'Rg'),
              12: ('Zn', 'Cd', 'Hg', 'Cn'), 13: ('B', 'Al', 'Ga', 'In', 'Tl', 'Nh'), 14 : ('C', 'Si', 'Ge', 'Sn', 'Pb', 'Fl'),
              15 : ('N', 'P', 'As', 'Sb', 'Bi', 'Mc'), 16 : ('O', 'S', 'Se', 'Te', 'Po', 'Lv'), 17: ('F', 'Cl', 'Br', 'I', 'At', 'Ts'),
              18 : ('He', 'Ne', 'Ar', 'Kr', 'Xe', 'Rn', 'Og')}

    periods = {1 : ('H', 'He'), 2 : ('Li', 'Be', 'B', 'C', 'N', 'O', 'F', 'Ne'), 3 : ('Na', 'Mg', 'Al', 'Si', 'P', 'S', 'Cl', 'Ar'),
               4 : ('K', 'Ca', 'Sc', 'Ti', 'V', 'Cr', 'Mn', 'Fe', 'Co', 'Ni', 'Cu', 'Zn', 'Ga', 'Ge', 'As', 'Se', 'Br', 'Kr'),
               5 : ('Rb', 'Sr', 'Y', 'Zr', 'Nb', 'Mo', 'Tc', 'Ru', 'Rh', 'Pd', 'Ag', 'Cd', 'In', 'Sn', 'Sb','Te', 'I', 'Xe'),
               6 : ('Cs', 'Ba', 'La', 'Ce', 'Pr', 'Nd', 'Pm', 'Sm', 'Eu', 'Gd' ,'Tb', 'Dy', 'Ho', 'Er', 'Tm' ,'Yb', 'Lu', 'Hf' ,'Ta', 'W',
                   'Ta', 'W', 'Re', 'Os', 'Ir', 'Pt', 'Au', 'Hg', 'Tl', 'Pb', 'Bi', 'Po', 'At', 'Rn'),
               7 : ('Fr', 'Ra', 'Ac', 'Th', 'Pa', 'U', 'Np', 'Pu', 'Am', 'Cm', 'Bk', 'Cf', 'Es', 'Fm', 'Md', 'No', 'Lr', 'Rf', 'Db',
                    'Sg', 'Bh', 'Hs', 'Mt', 'Ds', 'Rg', 'Cn', 'Nh', 'Fl', 'Mc', 'Lv', 'Ts', 'Og')}

    types = {'Alkali Metal' : groups[1][1::], 'Alkaline Earth Metal' : groups[2], 'Transition Metal' : periods[4][2:12]+periods[5][2:12]+periods[5][3:12]+periods[6][0:2]+periods[6][17:28]+periods[7][17:26],
             'Non-metal' : ('C', 'N','P', 'S', 'Se', 'O'), 'Halogen' : groups[17], 'Noble Gas' :  groups[18], 'Metal' : ('Al','Ga','In','Tl','Nh','Sn','Pb','Fl','Bi','Mc','Lv'),
             'Metalloid' : ('B','Si','Ge','As','Sb','Te','Po'), 'Lanthanide': periods[6][2:17], 'Actinide':periods[7][2:17], 'Special':('H')}
    
    def element(self, symbol):
        if symbol in self.symbols:
            element = self.elements[self.symbols.index(symbol)]
            return element
        else:
            raise Symbol_Not_Found_Error(symbol)

    def symbol(self, element):
        if element in self.elements:
            symbol = self.symbols[self.elements.index(element)]
            return symbol
        else:
            raise Element_Not_Found_Error(element)

    def atomic_number(self, element):
        if element in self.elements:
            i = self.elements.index(element)
        elif element in self.symbols:
            i = self.symbols.index(element)
        else:
            raise Element_Not_Found_Error(element)
        
        atm = self.atomic_numbers[i]
        return atm

    def electronegativity(self, element):
        if element in self.elements:
            i = self.elements.index(element)
        elif element in self.symbols:
            i = self.symbols.index(element)
        else:
            raise Element_Not_Found_Error(element)
        
        en = self.electronegativities[i]
        return en

    def atomic_mass(self, element):
        if element in self.elements:
            i = self.elements.index(element)
        elif element in self.symbols:
            i = self.symbols.index(element)
        else:
            raise Element_Not_Found_Error(element)
        
        am = self.atomic_masses[i]
        return am

    def discovery(self, element):
        if element in self.elements:
            i = self.elements.index(element)
        elif element in self.symbols:
            i = self.symbols.index(element)
        else:
            raise Element_Not_Found_Error(element)
        
        d = self.discoveries[i]
        return d

    def electronic_configuration(self, element):
        if element in self.elements:
            i = self.elements.index(element)
        elif element in self.symbols:
            i = self.symbols.index(element)
        else:
            raise Element_Not_Found_Error(element)
        
        ec = self.electronic_configurations[i]
        return ec

    def group(self, element):
        if element in self.elements:
            index = self.elements.index(element)
            sym = self.symbols[index]
        elif element in self.symbols:
            sym = element
        else:
            raise Element_Not_Found_Error(element)

        for g in range(1, 19):
            if sym in self.groups[g]:
                return g

    def period(self, element):
        if element in self.elements:
            index = self.elements.index(element)
            sym = self.symbols[index]
        elif element in self.symbols:
            sym = element
        else:
            raise Element_Not_Found_Error(element)

        for p in range(1, 8):
            if sym in self.periods[p]:
                return p

    def element_type(self, element):
        if element in self.elements:
            index = self.elements.index(element)
            sym = self.symbols[index]
        elif element in self.symbols:
            sym = element
        else:
            raise Element_Not_Found_Error(element)

        for key,value in self.types.items():
            if sym in value:
                return key

    def is_symbol(self, symbol):
        if symbol in self.symbols:
            return True
        else:
            return False

    def is_element(self, element):
        if element in self.elements:
            return True
        else:
            return False

    def is_element_or_symbol(self, x):
        if x in self.elements:
            return 'Element'
        elif x in self.symbols:
            return 'Symbol'
        else:
            return None
        
    def properties(self, element):
        test = self.is_element_or_symbol(element)
        atomic_number = self.atomic_number(element)
        atomic_mass = self.atomic_mass(element)
        discovery = self.discovery(element)
        electronegativity = self.electronegativity(element)
        electronic_configuration = self.electronic_configuration(element)
        group = self.group(element)
        period = self.period(element)
        Type = self.element_type(element)
        if test == 'Element':
            name = element
            symbol = self.symbols[atomic_number-1]
        elif test == 'Symbol':
            symbol = element
            name = self.elements[atomic_number-1]
        else:
            raise Element_Not_Found_Error(element)

        details = {'Name' : name, 'Symbol' : symbol, 'Atomic Number' : atomic_number, 'Atomic Mass' : atomic_mass, 'Electronegativity' : electronegativity,
                   'Electronic Configuration' : electronic_configuration, 'Group' : group, 'Period' : period, 'Discovery' : discovery, 'Type' : Type}
        return details

' ' ' Test ' ' '
if __name__ == '__main__':
    p = periodic_table()
    gr = p.groups
    pr = p.periods
    display1 = False
    display2 = False
    lanthanides = []
    actinides = []
    for period in pr.keys():
        for element in pr[period]:
            if 57<=p.atomic_number(element)<=71:
                lanthanides.append(element)
                if display1 == False:
                    print('57-71', end = ' ')
                    display1 = True
            elif 89<=p.atomic_number(element)<=103:
                actinides.append(element)
                if display2 == False:
                    print('89-103', end = ' ')
                    display2 = True
            else:
                print(element, end =' ')
        print()

    print()
    for lanthanide in lanthanides:
        print(lanthanide, end = ' ')
    print()

    for actinide in actinides:
        print(actinide, end = ' ')
    print()

