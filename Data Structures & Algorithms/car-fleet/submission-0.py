class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # we can calculate time before arrival for each car
        # if we have the time [1, 2, 3] we have 1 fleet
        # if we have the time [4, 2, 1, 3] we have 2 fleets
        order = sorted(range(len(position)), key=lambda i: position[i])
        time = [ (target - position[idx]) / speed[idx] for idx in order ]
        # time = []
        count = 0
        # for i in range(len(position)):
        #     time.append((target-order[i])/speed[i])
        
        
        maxtime = float('-inf')
        for i in range(len(time)-1, -1, -1):
            if time[i] > maxtime:
                maxtime = time[i]
                count += 1
            else:
                continue
        return count
