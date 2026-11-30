class Solution:
    def largestInteger(self, num: int) -> int:
        if num<10:
            return num

        digits = [int(n) for n in str(num)]
        evens = [n for n in digits if n%2==0]
        odds = [n for n in digits if n%2]

        evens.sort(reverse = True)
        odds.sort(reverse = True)
        ans = []

        for n in digits:
            if n%2:
                ans.append(odds.pop(0))
            else:
                ans.append(evens.pop(0))
        

        return int("".join(str(i) for i in ans))