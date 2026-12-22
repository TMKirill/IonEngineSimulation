import matplotlib.pyplot as plt
from matplotlib.figure import Figure
from matplotlib.animation import FuncAnimation
import numpy as np

class PlotBuilder():
    def __init__(self):
        pass
    
    def showPlots(self):
        plt.show()

    def setData(self, data: list):
        self.__rows = 1
        self.__cols = 1
        if len(data) > 3:
            self.__rows = len(data) // 2 + len(data) % 2
            self.__cols = 2
        else:
            self.__rows = len(data)
        self.__fig, self.__axs = plt.subplots(self.__rows, self.__cols, squeeze=0, figsize=(10, 10))
        row = 0
        col = 0
        for sample in data:
            self.__axs[row, col].plot(sample['x'], sample['y'], '.-')
            self.__axs[row, col].set_title(sample['label'])
            row += 1
            if row == self.__rows:
                row = 0
                col += 1
        self.__fig.tight_layout()

    def update_data(self, data: list):
        if self.__fig:
            row = 0
            col = 0
            for sample in data:
                self.__axs[row, col].clear()
                self.__axs[row, col].plot(sample['x'], sample['y'], '.-')
                self.__axs[row, col].set_title(sample['label'])
                row += 1
                if row == self.__rows:
                    row = 0
                    col += 1
        else:
            self.setData(data)

    def getFig(self):
        return self.__fig
