class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        n = len(temperatures)
        
        if n == 1:
            return [0]

        res = [0] * n
        highest_temp = float('-inf')

        for day in range(n-1, -1, -1):
            temp = temperatures[day]
            if temp >= highest_temp:
                highest_temp = temp
                continue

            days = 1

            while temperatures[day + days] <= temp:
                days += res[day + days]
            res[day] = days
        return res

        