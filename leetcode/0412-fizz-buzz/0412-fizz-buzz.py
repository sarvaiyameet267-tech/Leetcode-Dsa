class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        x=[]
        for i in range(1,n+1):
            if i%15==0:
                x.append("FizzBuzz")
            elif i%3==0:
                x.append("Fizz")
            elif i%5==0:
                x.append("Buzz")
            else:
               x.append(f"{i}")        
        return x
        