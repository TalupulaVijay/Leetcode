class Solution:
    def convertTemperature(self, celsius: float) -> list[float]:
        k=celsius+273.15
        f=(9/5*celsius)+32
        return [k,f]
        