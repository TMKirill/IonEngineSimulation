import matplotlib.pyplot as plt
import numpy as np
from ionic_engine import BBEIonicEngine, ESIonicEngine
from importer import Importer
from plots import PlotBuilder
from interface import Interface
from tools import getNoise

N2_MOBILITY = 1.5 * 0.01**2

def main ():

    grid_gap = 0.5*10**-3
    hole_count = 14860
    screen_hole_diameter = 1.9*10**-3
    screen_hole_thickness = 0.38*10**-3

    es_ionic_engine = ESIonicEngine(grid_gap)

    gap = 0.06
    length = 0.1
    wire_radius = 0.01*10**-3
    h2 = 0.04

    bbe_ionic_engine = BBEIonicEngine(gap, length, wire_radius, h2)

    plot_builder = PlotBuilder(bbe_ionic_engine)
    interface = Interface(plot_builder)
    interface.runInterface()

    # time = 100
    # time_array = range(time)
    # voltages = getNoise(10000, time, 0.1)
    # thrust = []
    # current = []
    # power = []
    # efficiency = []
    # for voltage in voltages:
    #     # voltage = (i + 10) * 1000
    #     ionic_engine.setVoltage(voltage)
    #     data = ionic_engine.calcData()
    #     # voltages.append(voltage)
    #     thrust.append(data['thrust'])
    #     current.append(data['current'])
    #     power.append(data['power'])
    #     efficiency.append(data['efficiency'])

    
    # plt.scatter(powers, diviations)
    # print(ionicEngine.getAllData())

    # fig, (ax1, ax2, ax3, ax4) = plt.subplots(4, 1)
    # fig.suptitle('A tale of 2 subplots')
    # ax1.plot(time_array, thrust, '.-')
    # ax2.plot(time_array, current, '.-')
    # ax3.plot(time_array, power, '.-')
    # ax4.plot(time_array, efficiency, '.-')
    # plt.plot(powers, teoretical_forces)
    # plt.ylabel('Force / G, g')
    # plt.ylabel('Error, %')
    # plt.xlabel('Power, W')
    # plt.show()

if __name__ == '__main__':
    main()