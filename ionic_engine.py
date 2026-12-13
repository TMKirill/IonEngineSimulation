import numpy as np

AIR_MOBILITY = 1.5 * 0.01**2
MAX_VOLTAGE =  10000 * 10**2
ELECTRIC_CONST = 8.85*10**-12
G = 9.81

class BBEIonicEngine:

    def __init__(self, gap, length, wire_radius, h2):
        self.__gap = gap
        self.__length = length
        self.__wire_radius = wire_radius
        self.__h2 = h2
        self.__voltage = 0
        self.__data = []

    def calcSimpleThrust(self, current):
        force = (current * self.__gap)/(AIR_MOBILITY)
        return force

    def setVoltage(self, voltage):
        self.__voltage = voltage

    def setGap(self, gap):
        if gap < 0.01:
            gap = 0.01
        if gap > 1:
            gap = 1
        self.__gap = gap

    def getGap(self):
        return self.__gap

    def getLength(self):
        return self.__length

    def getWireRadius(self):
        return self.__wire_radius

    def getH2(self):
        return self.__h2

    def getVoltage(self):
        return self.__voltage

    def getAllData(self):
        return self.__data

    def calcData(self):
        interim = np.log(1+(self.__h2/(self.__wire_radius+self.__gap)))
        capacity = (2*ELECTRIC_CONST*self.__length*interim)/(np.log((self.__h2/self.__wire_radius)*interim))
        self.__thrust = ((self.__voltage*capacity)**2/ELECTRIC_CONST)*(1/(2*self.__length*np.pi*self.__wire_radius)-1/(2*self.__length*self.__h2))
        self.__current = (self.__thrust * AIR_MOBILITY) / self.__gap
        self.__power = self.__current * self.__voltage
        if(self.__voltage/self.__gap > MAX_VOLTAGE):
            self.__thrust = 0
        data = {
            'thrust' : self.__thrust,
            'current' : self.__current,
            'power' : self.__power,
            'efficiency' : self.__thrust / self.__power,
        }
        self.__data.append(data)
        return data

    
class ESIonicEngine:

    def __init__(self, grid_gap, specific_impulse, propellant):
        self.grid_gap = grid_gap
        self.specific_impulse = specific_impulse
        self.propellant = propellant
        self.propellant_mass = self.__propellantMassCalc()

    def __propellantMassCalc(self):
        propellant_mass_table = {
            'Argon' : 39.9,
            'Xenon' : 131.29,
            'Mercury' : 200.59,
        }
        self.propellant_mass = propellant_mass_table[self.propellant]
        return self.propellant_mass

    def __calcVoltage(self):
        self.voltage = self.propellant_mass * self.specific_impulse**2 / 2 * ELECTRIC_CONST
        return self.voltage

    def calcThrust(self, voltage):
        force = 4/3
        return force

    