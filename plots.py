import matplotlib.pyplot as plt
import numpy as np

class PlotBuilder():
    def __init__(self, ionic_engine):
        self.ionic_engine = ionic_engine

    def setData(self, data):
        fig, self.axs = plt.subplots(2, 2)
        thrust = []
        current = []
        power = []
        efficiency = []
        time_array = []
        voltages = [
            10000,
            11000,
            12000,
            13000,
            14000,
        ]
        for voltage in voltages:
            self.ionic_engine.setVoltage(voltage)
            thrust_data = self.ionic_engine.calcData()
            thrust.append(thrust_data['thrust'])
            current.append(thrust_data['current'])
            power.append(thrust_data['power'])
            efficiency.append(thrust_data['efficiency'])
        self.axs[0, 0].plot(voltages, thrust, '.-')
        self.axs[0, 1].plot(voltages, current, '.-')
        self.axs[1, 0].plot(voltages, power, '.-')
        self.axs[1, 1].plot(voltages, efficiency, '.-')
    
    def showPlots(self):
        plt.show()



    # for key in range(len(forces)):
    #     data = [forces[key], teoretical_forces[key]]
    #     plt.plot([powers[key], powers[key]], data, color='0')

    # plt.scatter(powers, teoretical_forces, s=20, facecolor='g')
    # plt.scatter(powers, forces, s=20, facecolor='r')