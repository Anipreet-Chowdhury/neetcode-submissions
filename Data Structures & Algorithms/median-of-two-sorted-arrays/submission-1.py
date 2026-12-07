class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A,B = nums1, nums2
        tot = len(A) + len(B)
        half = tot//2

        if len(B) < len(A):
            A,B = B,A
        
        l,r = 0, len(A)-1
        while True:
            i = (l+r)//2
            j = half - i - 2

            LA = A[i] if i >= 0 else float('-inf')
            LB = B[j] if j >= 0 else float('-inf')
            RA = A[i+1] if (i+1) < len(A) else float('inf')
            RB = B[j+1] if (j+1) < len(B) else float('inf')

            if LA <= RB and LB <= RA:
                if tot % 2:
                    return min(RA,RB)
                return (min(RA,RB) + max(LA,LB))/2
            elif LA > RB:
                r = i-1
            else:
                l = i+1 