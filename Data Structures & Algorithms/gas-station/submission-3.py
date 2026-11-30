class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:

        

        if sum(gas) < sum(cost):
            return -1

        if (len(gas) == 1):
            return 0


        start_index = 0
        curr_index = 1

        curr_gas = gas[0] - cost[0]

        while start_index != curr_index:

            if curr_gas < 0:
                start_index = curr_index
                curr_index = start_index
                curr_gas = 0

            curr_gas += gas[curr_index]
            curr_gas -= cost[curr_index]

            curr_index = (curr_index+1) % len(gas)

            # path is dead


        return start_index



        