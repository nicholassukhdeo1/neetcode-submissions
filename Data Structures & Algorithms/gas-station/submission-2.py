class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:

        

        if sum(gas) < sum(cost):
            return -1

        if (len(gas) == 1) and (gas[0] >= cost[0]):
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


        # start at station 2

        # stop my path the moment i realize

        # i cant reach the next gas station

        # and also take note of the fact

        # that for the next candidate gas station i want to try

        # it actually should be at the gas station inside that path that i could not reach

        # and then the end candidate of potential stations
        # to start at would be up until the index before

        # that failed path.. and you'd repeat that logic

        # until you land on a gas station that you can do 
        # the cycle with


        