import numpy as np
import math
from tools import prepareData 

AIR_MOBILITY = 1.5 * 0.01**2
MAX_VOLTAGE =  10000 * 10**2
ELECTRIC_CONST = 8.85*10**-12
ELEMENTARY_CHARGE = 1.6 * 10**-19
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
        return round(self.__gap, 2)

    def getLength(self):
        return self.__length

    def getWireRadius(self):
        return self.__wire_radius

    def getH2(self):
        return self.__h2

    def getVoltage(self):
        return self.__voltage

    def getPreparedAllCalculatedData(self):
        return prepareData(self.__data)
    
    def getAllCalculatedData(self):
        return self.__data

    def getAllData(self):
        data = {
            'Gap' : self.getGap(),
            'Length' : self.__length,
            'WireRadius' : self.__wire_radius,
            'H2' : self.__h2,
            'Voltage' : self.__voltage,
        }
        return data

    def calcData(self):
        interim = np.log(1+(self.__h2/(self.__wire_radius+self.__gap)))
        capacity = (2*ELECTRIC_CONST*self.__length*interim)/(np.log((self.__h2/self.__wire_radius)*interim))
        self.__thrust = ((self.__voltage*capacity)**2/ELECTRIC_CONST)*(1/(2*self.__length*np.pi*self.__wire_radius)-1/(2*self.__length*self.__h2))
        self.__current = (self.__thrust * AIR_MOBILITY) / self.__gap
        self.__power = self.__current * self.__voltage
        if(self.__voltage/self.__gap > MAX_VOLTAGE):
            self.__thrust = 0
        data = {
            'voltage' : self.__voltage,
            'gap' : self.__gap,
            'thrust' : self.__thrust,
            'current' : self.__current,
            'power' : self.__power,
            'efficiency' : self.__thrust / self.__power,
        }
        self.__data.append(data)
        return data

    
class ESIonicEngine:

    def __init__(self, grid_gap, specific_impulse, propellant, hole_count, accelerator_grid_diameter, screen_hole_diameter, screen_hole_thickness, net_voltage):
        self.__grid_gap = grid_gap
        self.__specific_impulse = specific_impulse
        self.__propellant = propellant
        self.__hole_count = hole_count
        self.__accelerator_grid_diameter = accelerator_grid_diameter
        self.__screen_hole_diameter = screen_hole_diameter
        self.__screen_hole_thickness = screen_hole_thickness
        self.__propellant_mass = self.__calcPropellantMass()
        self.__net_voltage = net_voltage
        self.__total_voltage = self.__calcTotalVoltage()
        self.__r_value = self.__calcRValue()
        self.__data = []

    def __calcPropellantMass(self):
        propellant_mass_table = {
            'Argon' : 39.9,
            'Xenon' : 131.29,
            'Mercury' : 200.59,
        }
        return propellant_mass_table[self.__propellant] * 1.6 * 10 ** -27

    def __calcTotalVoltage(self):
        self.__total_voltage = (self.__propellant_mass * self.__specific_impulse ** 2) / (2 * ELEMENTARY_CHARGE)
        return self.__total_voltage

    def __calcRValue(self):
        self.__r_value = self.__net_voltage / self.__total_voltage
        print('R value: ' + str(self.__r_value))
        if self.__r_value < 0.1:
            print('To big total voltage')
        elif self.__r_value > 0.75:
            print('To small total voltage')
        return self.__r_value

    def setNetVoltage(self, net_voltage):
        self.__net_voltage = net_voltage
        self.__calcRValue()

    def setGridGap(self, grid_gap):
        if grid_gap < 0.5 * 10 ** -3:
            grid_gap = 0.5 * 10 ** -3
        if grid_gap > 1 * 10 ** -3:
            grid_gap = 1 * 10 ** -3
        self.__grid_gap = grid_gap

    def calcData(self):
        self.__thrust = (8/9) * ELECTRIC_CONST * (self.__total_voltage / self.__grid_gap) ** 2 * math.sqrt(self.__r_value)
        self.__current = self.__calcCurrent()
        self.__power = self.__current * self.__net_voltage
        data = {
            'net voltage' : self.__net_voltage,
            'gap' : self.__grid_gap,
            'thrust' : self.__thrust,
            'current' : self.__current,
            'power' : self.__power,
            'efficiency' : self.__thrust / self.__power,
        }
        print(data)
        self.__data.append(data)
        return data

    def __calcCurrent(self):
        current = (np.pi / 9) * ELECTRIC_CONST * math.sqrt((2 * ELEMENTARY_CHARGE) / self.__propellant_mass) * (self.__accelerator_grid_diameter / ((self.__grid_gap + self.__screen_hole_thickness) ** 2 + (self.__screen_hole_diameter ** 2 / 4))) * (self.__total_voltage) ** (3/2) * self.__hole_count
        return current

    def getGridGap(self):
        return round(self.__grid_gap, 4)

    def getSpecificImpulse(self):
        return self.__specific_impulse

    def getPropellant(self):
        return self.__propellant

    def getHoleCount(self):
        return self.__hole_count

    def getAcceleratorGridDiameter(self):
        return self.__accelerator_grid_diameter

    def getScreenHoleDiameter(self):
        return self.__screen_hole_diameter

    def getScreenHoleThickness(self):
        return self.__screen_hole_thickness
    
    def getNetVoltage(self):
        return self.__net_voltage

    def getTotalVoltage(self):
        return self.__total_voltage
    
    def getRValue(self):
        return self.__r_value

    def getAllData(self):
        data = {
            'Grid gap' : self.getGridGap(),
            'Specific impulse' : self.__specific_impulse,
            'Propellant' : self.__propellant,
            'Hole count' : self.__hole_count,
            'Accelerator grid diameter' : self.__accelerator_grid_diameter,
            'Screen hole diameter' : self.__screen_hole_diameter,
            'Screen hole thickness' : self.__screen_hole_thickness,
            'Net voltage' : self.__net_voltage,
            'Total voltage' : self.__total_voltage,
            'R value' : self.__r_value,
        }
        return data

    def getPreparedAllCalculatedData(self):
        return prepareData(self.__data)

    def getAllCalculatedData(self):
        return self.__data

    