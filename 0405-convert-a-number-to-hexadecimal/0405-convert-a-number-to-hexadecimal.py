class Solution:
    def toHex(self, num: int) -> str:
        if num==0:
            return "0"
        hexcc="0123456789abcdef"
        num=num&0xffffffff
        result=""
        while num>0:
            rem=num%16
            result=hexcc[rem]+result
            num//=16
        return result    
        