class Solution:
    def largestPalindrome(self, n: int) -> int:
        if n == 1:
            return 9
        maxi = 10 ** n   
        for z in range(2, maxi): 
            left = maxi - z
            right = int(str(left)[::-1]) 
            
            discriminant = z ** 2 - 4 * right 
            if discriminant < 0: 
                continue
            else: 
                root_1 = (z + discriminant ** 0.5) / 2
                root_2 = (z - discriminant ** 0.5) / 2
                if root_1.is_integer() or root_2.is_integer():
                    return (maxi * left + right) % 1337