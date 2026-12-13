import random as rd

def calcDiviation(real_value, teoretical_value):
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
    