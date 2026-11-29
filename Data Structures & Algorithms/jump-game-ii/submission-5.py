class Solution:
    def jump(self, nums: List[int]) -> int:
        



        
        # track the 

        if len(nums) == 1:
            return 0


        n_interval_begin = 1

        n_interval_end = nums[0]

        count = 1


        biggest_num = -1



        while n_interval_end < (len(nums)-1):

            # find biggest next jump inside next interval

            print(f"n_interval_begin is: {n_interval_begin}")
            print(f"n_interval_end is: {n_interval_end}")

            for i in range(n_interval_begin,n_interval_end+1):

                candidate = i + nums[i]

                print(f"current candidate is: {nums[i]}")

                biggest_num = max(biggest_num,candidate)




            n_interval_begin = n_interval_end + 1
            n_interval_end = biggest_num

            count += 1




        return count



