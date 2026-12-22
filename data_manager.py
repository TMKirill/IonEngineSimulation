import pandas as pd

class DataManager():
    def __init__(self):
        pass

    def importFile(self, file_address):
        self.data = self.__prepareData(pd.read_excel(file_address))
        return 

    def getData(self):
        return self.data

    def __prepareData(self, data):
        preparedData = []
        for k, row in data.iterrows():
            preparedData.append(dict(row))
        return preparedData


data = [
    {
        'power' : 6.7,
        'voltage' : 20000,
        'length' : 0.065,
        'mass' : 0.00144,
    },
    {
        'power' : 9.6,
        'voltage' : 22000,
        'length' : 0.065,
        'mass' : 0.00212,
    },
    {
        'power' : 12.9,
        'voltage' : 25000,
        'length' : 0.065,
        'mass' : 0.00291,
    },
    {
        'power' : 2.9,
        'voltage' : 15000,
        'length' : 0.045,
        'mass' : 0.00029,
    },
    {
        'power' : 7,
        'voltage' : 20000,
        'length' : 0.045,
        'mass' : 0.0013,
    },
    {
        'power' : 21.47,
        'voltage' : 28000,
        'length' : 0.045,
        'mass' : 0.00291,
    },
    {
        'power' : 2.68,
        'voltage' : 6000,
        'length' : 0.015,
        'mass' : 0.00076,
    },
    {
        'power' : 12.16,
        'voltage' : 10000,
        'length' : 0.015,
        'mass' : 0.0054,
    },
    {
        'power' : 21.6,
        'voltage' : 12000,
        'length' : 0.015,
        'mass' : 0.00964,
    },
    {
        'power' : 58.8,
        'voltage' : 16500,
        'length' : 0.015,
        'mass' : 0.0193,
    },
]