class Solution:
    convertTemperature=lambda self,celsius:list(map(lambda c:[c+273.15,(9/5*c+32)],[celsius]))[0]
