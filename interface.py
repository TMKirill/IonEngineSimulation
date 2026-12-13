from tkinter import *
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import numpy as np
import random as rd

class Interface():
    def __init__(self, plot_builder):
        self.plot_builder = plot_builder
        self.root=Tk()
        self.button = Button(
            self.root,
            text="Click Me",
            command=self.buttonClicked
        )
        self.button.pack(pady=20)

    def runInterface(self):
        self.root.mainloop()

    def buttonClicked(self):
        self.plot_builder.setData(0)
        self.plot_builder.showPlots()

    
    # def buttonClicked(self):
    #     # fig, ax = plt.subplots()             # Create a figure containing a single Axes.
    #     # ax.plot([1, 2, 3, 4], [1, 4, 2, 3])  # Plot some data on the Axes.
    #     # plt.show()
    #     # initial data
    #     self.x = [1]
    #     self.y = [rd.randint(1,10)]

    #     # creating the first plot and frame
    #     fig, ax = plt.subplots()
    #     self.graph = ax.plot(self.x,self.y,color = 'g')[0]
    #     plt.ylim(0,10)

    #     anim = FuncAnimation(fig, self.update, frames = None)
    #     plt.show()

    # # updates the data and graph
    # def update(self, frame):
    #     # updating the data
    #     self.x.append(self.x[-1] + 1)
    #     self.y.append(rd.randint(1,10))

    #     # creating a new graph or updating the graph
    #     self.graph.set_xdata(self.x)
    #     self.graph.set_ydata(self.y)
    #     plt.xlim(self.x[0], self.x[-1])