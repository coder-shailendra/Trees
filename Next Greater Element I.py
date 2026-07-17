class Solution(object):
    def nextGreaterElement(self, nums1, arr):
        n = len(arr)
        ans = {}
        st = []
        for i in range(n - 1, -1, -1):
            while len(st) > 0 and st[-1] <= arr[i]:
                st.pop()
            if len(st) == 0:
                ans[arr[i]] = -1
            else:
                ans[arr[i]] = st[-1]
            st.append(arr[i])
        res = []
        for num in nums1:
            res.append(ans[num])
        return res
nums1 = [4, 1, 2]
arr = [1, 3, 4, 2]
obj = Solution()
result = obj.nextGreaterElement(nums1, arr)
print("Next Greater Elements:", result)