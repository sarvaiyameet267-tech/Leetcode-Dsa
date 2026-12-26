class Solution:
    def convertTemperature(self, celsius: float) -> list[float]:
        x=[]
        m=celsius + 273.15
        n=celsius*1.80+32.00
        x.append(m)
        x.append(n)
        return x