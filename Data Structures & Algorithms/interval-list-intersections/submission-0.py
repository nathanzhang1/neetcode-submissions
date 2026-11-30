class Solution:
    def intervalIntersection(self, firstList: list[list[int]], secondList: list[list[int]]) -> list[list[int]]:
        i, j = 0, 0
        out = []

        while i < len(firstList) and j < len(secondList):
            start1, end1 = firstList[i]
            start2, end2 = secondList[j]

            start = max(start1, start2)
            end = min(end1, end2)

            if start <= end:
                out.append([start, end])
            
            if end1 < end2:
                i += 1
            else:
                j += 1
        
        return out


# Two pointers:
# At interval i, j: start = max(startA, startB), end = min(endA, endB)
# If start <= end, can add this interval to output
# Advance pointer of the interval that ends first
    