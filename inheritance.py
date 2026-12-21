class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        self.nums=nums

        for i in range(len(self.nums)-1):
            if self.nums[i]+self.nums[i+1]==target:
                return [i,i+1]


        
        



nums=Solution()
print(nums.twoSum([2,7,11,15],9))

print("never forget today n tomorrow")
print("I need to complete my digital licensce in the first place")
print("Can two commits have same name?")
print("Yes they can")