# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""
import numpy as np
import matplotlib.pyplot as plt

#exercise 1.1 CHANGE
#1
age = (21)
name = ("Jonathan")
Favourite_foods = ["pizza","Chicken and rice", "erwtensoep"]
print(Favourite_foods)
Book = {'Hoofdpersoon':'Theije',
        'doel': 'maak ring kapot',
        'vriendjes': 'elmo de elf'}
print(Book['doel'])
type(Book)

#exercise 1.2 Change
#1
def fahrenheit_to_celsius(F_temp):
    C_temp = ((F_temp-32)/1.8)
    return C_temp
fahrenheit_to_celsius(212)

#2
Data_list = [4.2, 7.1, 2.9, 8.5, 5.0]
def stats(data):
    mean = np.mean(Data_list)
    minimum = np.min(Data_list)
    maximum = np.max(Data_list)
    return {'mean': mean,
            'minimum': minimum,
            'maximum' :maximum}
print(stats(Data_list))

#3
def is_leap_year(year) :
    if year % 4 == 0:
        return 'true'
    elif year % 400 == 0:
        return 'true'
    else:
        return 'false'
is_leap_year(32)

# exercise 1.3

    