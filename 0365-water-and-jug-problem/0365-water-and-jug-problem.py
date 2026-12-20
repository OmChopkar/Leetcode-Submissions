class Solution:
    def canMeasureWater(self, x: int, y: int, target: int) -> bool:
        if target==0:
            return True

        total_capacity=x+y
        if target<0 or target>total_capacity:
            return False

        a=x
        b=y
        while b!=0:
            a,b=b,a%b

        if a==0:
            return False

        if target%a==0:
            return True
        else:
            return False