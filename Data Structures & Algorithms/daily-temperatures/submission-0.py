class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        warmer_days = [0] * len(temperatures)
        stack = []

        for today, temp in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < temp:
                colder_day = stack.pop()
                warmer_days[colder_day] = today - colder_day
            
            stack.append(today)


        return warmer_days