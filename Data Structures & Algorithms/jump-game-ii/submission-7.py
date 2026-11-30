class Solution:
    def jump(self, nums: List[int]) -> int:
        


        if len(nums) == 1:
            return 0     

        count = 1

        n_interval_start = 1

        n_interval_end = nums[0]

        biggest_num = -1


        while n_interval_end < (len(nums)-1):



            for i in range(n_interval_start,n_interval_end+1):

                candidate = i + nums[i]

                biggest_num = max(biggest_num,candidate)


            n_interval_start = n_interval_end + 1
            n_interval_end = biggest_num

            count += 1


        return count