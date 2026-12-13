import pandas as pd

class Importer():
    def __init__(self):
        pass

    def import_file(self, file_address):
        self.data = pd.read_odf(file_address)
        return 

    def get_data(self):
        return self.data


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


data = [
    {
        'current' : 4*10**-6,
        'voltage' : 14000,
        'length' : 0.3,
        'force' : 0.05493,
    },
    {
        'current' : 16*10**-6,
        'voltage' : 18000,
        'length' : 0.3,
        'force' : 0.06592,
    },
    {
        'current' : 37*10**-6,
        'voltage' : 22000,
        'length' : 0.3,
        'force' : 0.08789,
    },
    {
        'current' : 68*10**-6,
        'voltage' : 26000,
        'length' : 0.3,
        'force' : 0.11261,
    },
    {
        'current' : 139*10**-6,
        'voltage' : 32000,
        'length' : 0.3,
        'force' : 0.14832,
    },
    {
        'current' : 200*10**-6,
        'voltage' : 36000,
        'length' : 0.3,
        'force' : 0.17304,
    },
]