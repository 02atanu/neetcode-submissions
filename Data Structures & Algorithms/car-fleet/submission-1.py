class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        if len(position) == 1:
            return 1
            
        cars = sorted(zip(position, speed), reverse = True)

        count = 0
        prev_time = 0.0

        for p,s in cars:
            time = (target - p)/s

            if time > prev_time:
                count += 1
                prev_time = time

        return count

        