from tkinter import *
from tkinter import ttk
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import numpy as np
import random as rd

class Interface():
    def __init__(self, bbe_plot_builder, es_plot_builder, bbe_ionic_engine, es_ionic_engine):
        self.__bbe_plot_builder = bbe_plot_builder
        self.__es_plot_builder = es_plot_builder
        self.__bbe_ionic_engine = bbe_ionic_engine
        self.__es_ionic_engine = es_ionic_engine
        self.__root=Tk()
        self.__tabControl = ttk.Notebook(self.__root)
        self.__initBBEEngineTab()
        self.__initESEngineTab()
        self.__tabControl.pack(expand=1, fill="both")

    def __initBBEEngineTab(self):
        self.__BBETab = ttk.Frame(self.__tabControl)
        self.__tabControl.add(self.__BBETab, text = 'Сімуляція іонного двигуна на ефекті Біфельда-Брауна', padding=5)
        data = self.__bbe_ionic_engine.getAllData()
        self.__BBEItems = []
        self.__BBEData = Frame(self.__BBETab)
        self.__packData(data, self.__BBEItems, self.__BBEData)
        self.__BBEFrameControl = Frame(self.__BBETab)
        self.__BBEFrameControlVoltage = Frame(self.__BBEFrameControl)
        self.__BBEFrameControlGap = Frame(self.__BBEFrameControl)
        self.__BBEEntrySetVoltage = Entry(
            self.__BBEFrameControlVoltage,
        )
        self.__BBEButtonSetVoltage = Button(
            self.__BBEFrameControlVoltage,
            text="Встановити зазанчену напругу",
            command=lambda: self.__BBEChangeVoltage(float(self.__BBEEntrySetVoltage.get()))
        )
        self.__BBEButtonIncreaseVoltage = Button(
            self.__BBEFrameControlVoltage,
            text="Збільшити напругу на 1000В",
            command=lambda: self.__BBEChangeVoltage(self.__bbe_ionic_engine.getVoltage() + 1000)
        )
        self.__BBEButtonDecreaseVoltage = Button(
            self.__BBEFrameControlVoltage,
            text="Зменшити напругу на 1000В",
            command=lambda: self.__BBEChangeVoltage(self.__bbe_ionic_engine.getVoltage() - 1000)
        )
        self.__BBEEntrySetGap = Entry(
            self.__BBEFrameControlGap,
        )
        self.__BBEButtonSetGap = Button(
            self.__BBEFrameControlGap,
            text="Встановити зазанчену відстань",
            command=lambda: self.__BBEChangeGap(float(self.__BBEEntrySetGap.get()))
        )
        self.__BBEButtonIncreaseGap = Button(
            self.__BBEFrameControlGap,
            text="Збільшити відстань на 0.01м",
            command=lambda: self.__BBEChangeGap(self.__bbe_ionic_engine.getGap() + 0.01)
        )
        self.__BBEButtonDecreaseGap = Button(
            self.__BBEFrameControlGap,
            text="Зменшити відстань на 0.01м",
            command=lambda: self.__BBEChangeGap(self.__bbe_ionic_engine.getGap() - 0.01)
        )
        self.__BBEData.pack(side=LEFT, padx=10)
        self.__BBEFrameControl.pack(side=RIGHT, fill="both", padx=10)
        self.__BBEFrameControlVoltage.pack(anchor=NW, pady=10)
        self.__BBEFrameControlGap.pack(anchor=NW, pady=10)
        self.__BBEEntrySetVoltage.pack(side = LEFT, padx=10, ipadx=5, ipady=5)
        self.__BBEButtonSetVoltage.pack(side = LEFT, padx=10, ipadx=5, ipady=5)
        self.__BBEButtonIncreaseVoltage.pack(side = LEFT, padx=10, ipadx=5, ipady=5)
        self.__BBEButtonDecreaseVoltage.pack(side = LEFT, padx=10, ipadx=5, ipady=5)
        self.__BBEEntrySetGap.pack(side = LEFT, padx=10, ipadx=5, ipady=5)
        self.__BBEButtonSetGap.pack(side = LEFT, padx=10, ipadx=5, ipady=5)
        self.__BBEButtonIncreaseGap.pack(side = LEFT, padx=10, ipadx=5, ipady=5)
        self.__BBEButtonDecreaseGap.pack(side = LEFT, padx=10, ipadx=5, ipady=5)

        self.__BBECanvas = FigureCanvasTkAgg(self.__bbe_plot_builder.getFig(), master=self.__BBEFrameControl)
        self.__BBETkCancal = self.__BBECanvas.get_tk_widget()
        self.__BBETkCancal.pack(fill="both")
        self.__BBECanvas.draw()

    def __initESEngineTab(self):
        self.__ESTab = ttk.Frame(self.__tabControl)
        self.__tabControl.add(self.__ESTab, text = 'Сімуляція електростатичного іонного двигуна', padding=5)
        data = self.__es_ionic_engine.getAllData()
        self.__ESItems = []
        self.__ESData = Frame(self.__ESTab)
        self.__packData(data, self.__ESItems, self.__ESData)
        self.__ESFrameControl = Frame(self.__ESTab)
        self.__ESFrameControlVoltage = Frame(self.__ESFrameControl)
        self.__ESFrameControlGap = Frame(self.__ESFrameControl)
        self.__ESEntrySetVoltage = Entry(
            self.__ESFrameControlVoltage,
        )
        self.__ESButtonSetVoltage = Button(
            self.__ESFrameControlVoltage,
            text="Встановити зазанчену напругу",
            command=lambda: self.__ESChangeNetVoltage(float(self.__ESEntrySetVoltage.get()))
        )
        self.__ESButtonIncreaseVoltage = Button(
            self.__ESFrameControlVoltage,
            text="Збільшити напругу на 50В",
            command=lambda: self.__ESChangeNetVoltage(self.__es_ionic_engine.getNetVoltage() + 50)
        )
        self.__ESButtonDecreaseVoltage = Button(
            self.__ESFrameControlVoltage,
            text="Зменшити напругу на 50В",
            command=lambda: self.__ESChangeNetVoltage(self.__es_ionic_engine.getNetVoltage() - 50)
        )
        self.__ESEntrySetGap = Entry(
            self.__ESFrameControlGap,
        )
        self.__ESButtonSetGap = Button(
            self.__ESFrameControlGap,
            text="Встановити зазанчену відстань",
            command=lambda: self.__ESChangeGridGap(float(self.__ESEntrySetGap.get()))
        )
        self.__ESButtonIncreaseGap = Button(
            self.__ESFrameControlGap,
            text="Збільшити відстань на 0.1мм",
            command=lambda: self.__ESChangeGridGap(self.__es_ionic_engine.getGridGap() + 0.1 * 10 ** -3)
        )
        self.__ESButtonDecreaseGap = Button(
            self.__ESFrameControlGap,
            text="Зменшити відстань на 0.1мм",
            command=lambda: self.__ESChangeGridGap(self.__es_ionic_engine.getGridGap() - 0.1 * 10 ** -3)
        )
        self.__ESData.pack(side=LEFT, padx=10)
        self.__ESFrameControl.pack(side=RIGHT, fill="both")
        self.__ESFrameControlVoltage.pack(anchor=NW, pady=10)
        self.__ESFrameControlGap.pack(anchor=NW, pady=10)
        self.__ESEntrySetVoltage.pack(side = LEFT, padx=10, ipadx=5, ipady=5)
        self.__ESButtonSetVoltage.pack(side = LEFT, padx=10, ipadx=5, ipady=5)
        self.__ESButtonIncreaseVoltage.pack(side = LEFT, padx=10, ipadx=5, ipady=5)
        self.__ESButtonDecreaseVoltage.pack(side = LEFT, padx=10, ipadx=5, ipady=5)
        self.__ESEntrySetGap.pack(side = LEFT, padx=10, ipadx=5, ipady=5)
        self.__ESButtonSetGap.pack(side = LEFT, padx=10, ipadx=5, ipady=5)
        self.__ESButtonIncreaseGap.pack(side = LEFT, padx=10, ipadx=5, ipady=5)
        self.__ESButtonDecreaseGap.pack(side = LEFT, padx=10, ipadx=5, ipady=5)

        self.__ESCanvas = FigureCanvasTkAgg(self.__es_plot_builder.getFig(), master=self.__ESFrameControl)
        self.__ESTkCancal = self.__ESCanvas.get_tk_widget()
        self.__ESTkCancal.pack(fill="both")
        self.__ESCanvas.draw()

    def __packData(self, data, items, tab):
        first = True
        for key, value in data.items():
            if first:
                bg = "white"
                first = False
            else:
                bg = "gray"
                first = True
            frame = Frame(tab, bg=bg)
            items.append({'frame' : frame, 'label' : Label(frame, text=key, bg=bg), 'value' : Label(frame, text=value, bg=bg)})

        for item in items:
            item['frame'].pack(fill="both", padx=10, pady=10)
            item['label'].pack(side = LEFT, padx=10)
            item['value'].pack(side = RIGHT, padx=10)

    def __updateData(self, data, items):
        i = 0
        for key, value in data.items():
            items[i]['value']['text'] = value
            i += 1

    def __BBEChangeVoltage(self, voltage):
        self.__bbe_ionic_engine.setVoltage(voltage)
        self.__bbe_ionic_engine.calcData()
        self.__updateBBEPlot(self.__bbe_ionic_engine.getPreparedAllCalculatedData())

    def __BBEChangeGap(self, gap):
        self.__bbe_ionic_engine.setGap(gap)
        self.__bbe_ionic_engine.calcData()
        self.__updateBBEPlot(self.__bbe_ionic_engine.getPreparedAllCalculatedData())

    def __ESChangeNetVoltage(self, net_voltage):
        self.__es_ionic_engine.setNetVoltage(net_voltage)
        self.__es_ionic_engine.calcData()
        self.__updateESPlot(self.__es_ionic_engine.getPreparedAllCalculatedData())

    def __ESChangeGridGap(self, grid_gap):
        self.__es_ionic_engine.setGridGap(grid_gap)
        self.__es_ionic_engine.calcData()
        self.__updateESPlot(self.__es_ionic_engine.getPreparedAllCalculatedData())

    def runInterface(self):
        self.__root.mainloop()

    def __updateBBEPlot(self, data):
        self.__bbe_plot_builder.update_data(data)
        self.__BBECanvas.draw_idle()
        self.__updateData(self.__bbe_ionic_engine.getAllData(), self.__BBEItems)

    def __updateESPlot(self, data):
        self.__es_plot_builder.update_data(data)
        self.__ESCanvas.draw_idle()
        self.__updateData(self.__es_ionic_engine.getAllData(), self.__ESItems)
