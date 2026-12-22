from ionic_engine import BBEIonicEngine, ESIonicEngine
from data_manager import DataManager
from plots import PlotBuilder
from interface import Interface
from tools import getNoise, prepareData

def main ():

    gap = 0.06
    length = 0.1
    wire_radius = 0.15*10**-3
    h2 = 0.04

    bbe_ionic_engine = BBEIonicEngine(gap, length, wire_radius, h2)

    grid_gap = 0.5*10**-3
    specific_impulse = 5000
    propellant = 'Xenon'
    hole_count = 14860
    accelerator_grid_diameter = 0.3
    screen_hole_diameter = 1.9*10**-3
    screen_hole_thickness = 0.38*10**-3
    net_voltage = 1200

    es_ionic_engine = ESIonicEngine(grid_gap, specific_impulse, propellant, hole_count, accelerator_grid_diameter, screen_hole_diameter, screen_hole_thickness, net_voltage)

    demo_type = int(input('Введіть номер: '))
    if demo_type == 1:
        bbe_ionic_engine.setVoltage(10000)
        es_ionic_engine.setNetVoltage(1200)
        bbe_ionic_engine.calcData()
        es_ionic_engine.calcData()
        bbe_data = bbe_ionic_engine.getPreparedAllCalculatedData()
        es_data = es_ionic_engine.getPreparedAllCalculatedData()
        bbe_plot_builder = PlotBuilder()
        es_plot_builder = PlotBuilder()
        bbe_plot_builder.setData(bbe_data)
        es_plot_builder.setData(es_data)
        interface = Interface(bbe_plot_builder, es_plot_builder, bbe_ionic_engine, es_ionic_engine)
        interface.runInterface()
    elif demo_type == 2:
        time = 100
        voltages = getNoise(10000, time, 0.1)
        for i in voltages:
            bbe_ionic_engine.setVoltage(i)
            bbe_ionic_engine.calcData()
        bbe_data = bbe_ionic_engine.getPreparedAllCalculatedData()
        bbe_plot_builder = PlotBuilder()
        bbe_plot_builder.setData(bbe_data)
        bbe_plot_builder.showPlots()
    elif demo_type == 3:
        data_manager = DataManager()
        data_manager.importFile('./data_table.ods')
        data = prepareData(data_manager.getData(), 'Voltage')
        plot_builder = PlotBuilder()
        plot_builder.setData(data)
        plot_builder.showPlots()
    elif demo_type == 4:
        for i in range(10):
            voltage = (i + 10) * 1000
            bbe_ionic_engine.setVoltage(voltage)
            bbe_ionic_engine.calcData()
        bbe_data = prepareData(bbe_ionic_engine.getAllCalculatedData(), 'voltage')
        bbe_plot_builder = PlotBuilder()
        bbe_plot_builder.setData(bbe_data)
        bbe_plot_builder.showPlots()
    elif demo_type == 5:
        bbe_ionic_engine.setVoltage(10000)
        for i in range(10):
            gap = (i + 1) / 100
            bbe_ionic_engine.setGap(gap)
            bbe_ionic_engine.calcData()
        bbe_data = prepareData(bbe_ionic_engine.getAllCalculatedData(), 'gap')
        bbe_plot_builder = PlotBuilder()
        bbe_plot_builder.setData(bbe_data)
        bbe_plot_builder.showPlots()
    elif demo_type == 6:
        bbe_data = [{'label' : 'Plot 1', 'x' : [1,2,3,4], 'y': [1,2,3,4]}, {'label' : 'Plot 2', 'x' : [1,2,3,4], 'y': [4,3,2,1]}]
        bbe_plot_builder = PlotBuilder()
        bbe_plot_builder.setData(bbe_data)
        bbe_plot_builder.showPlots()
    else:
        print('Невірне введення')

if __name__ == '__main__':
    main()