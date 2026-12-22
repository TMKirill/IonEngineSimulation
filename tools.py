import random as rd

def calcError(real_value, teoretical_value):
    absolute = teoretical_value - real_value
    relative = absolute * 100 / real_value
    return relative

def getNoise(base, length, force):
    noise = []
    value = base
    for i in range(length):
        value += rd.uniform(-1, 1) * force * 0.1 * base
        noise.append(value)
    return noise

def prepareData(rawData, mainX = None):
    keys = rawData[0].keys()
    data = []
    xData = []
    if not mainX:
        xData = range(len(rawData))
    for key in keys:
        xValues = xData if not mainX else []
        yValues = []
        for dataSemple in rawData:
            if mainX:
                xValues.append(dataSemple[mainX])
            yValues.append(dataSemple[key])
        if key != mainX and (len(set(yValues)) > 1 or len(yValues) == 1):
            data.append({'label' : key, 'x' : xValues, 'y' : yValues})
    return data
    