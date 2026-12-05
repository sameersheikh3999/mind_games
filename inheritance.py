class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        self.nums=nums

        for i in range(len(self.nums)-1):
            if self.nums[i]+self.nums[i+1]==target:
                return [i,i+1]


        
        



nums=Solution()
print(nums.twoSum([2,7,11,15],9))


print("need to understand data structures right ")
print("Now, we are getting down to the business")
print("Now, I feel like I am learning something new everyday that is a blessing for me")