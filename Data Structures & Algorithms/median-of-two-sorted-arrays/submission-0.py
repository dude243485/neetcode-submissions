class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        i = j = 0
        n = len(nums1) + len(nums2)
        pos = n // 2
        prev = curr = 0

        for _ in range(pos + 1):
            prev = curr
            if i < len(nums1) and (j >= len(nums2) or nums1[i] <= nums2[j]):
                curr = nums1[i]
                i += 1
            else:
                curr = nums2[j]
                j += 1

        return curr if n % 2 else (prev + curr) / 2