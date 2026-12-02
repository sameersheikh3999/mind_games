class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        self.nums=nums

        for i in range(len(self.nums)-1):
            if self.nums[i]+self.nums[i+1]==target:
                return [i,i+1]


        
        



nums=Solution()
print(nums.twoSum([2,7,11,15],9))


print("that is all for today huh!")
print("Today we need to learn something new")
print("Now is the time to commmit something new over here")
print("We changed our perception")
print("Now we need to commit again everything")