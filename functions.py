# -*- coding: utf-8 -*-
"""
Created on Fri May 29 11:02:36 2026

@author: djgve
"""

import numpy as np

#1
def fahrenheit_to_celsius(temp_f):
    """"Convert temperature in Fahrenheit to temperature in Celsius.

    Args:
        temp_f (float): temperature in Fahrenheit
    Returns:
        float: temperature in Celsius
    """
    temp_c = (temp_f - 32) * 5 / 9
    return temp_c

print(fahrenheit_to_celsius(32))
print(fahrenheit_to_celsius(212))

#2
def stats(data):
    """Return mean, minimum and maximum of list.
    """
    
    return np.mean(data), min(data), max(data)

numbers = [4.2, 7.1, 2.9, 8.5, 5.0]
mean, minimum, maximum = stats(numbers)

print("mean =", mean)
print("minimum =", minimum)
print("maximum =", maximum)

#3
def is_leap_year(year):
    """Test whether a year is a leap year, meaning it can be divided by 4 (except for century years). If so, then return True.
    """
    if year % 400 == 0:
        return True
    elif year % 100 == 0:
        return False
    elif year % 4 == 0:
        return True
    else:
        return False 

print(is_leap_year(2000))
print(is_leap_year(1900))
print(is_leap_year(2024))

a = 7
b = 10 
c = a + b
print(c)
