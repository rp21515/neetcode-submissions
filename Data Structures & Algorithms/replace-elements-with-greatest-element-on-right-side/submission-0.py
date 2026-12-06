class Solution:
    def replaceElements(self, arr: List[int]):
        greatest_arr = []
        for i in range(len(arr)):
            greatest = 0
            for j in range(i+1, len(arr)):
                if arr[j] > greatest:
                    greatest = arr[j]
                else:
                    continue
            greatest_arr.append(greatest)
        for a in range(len(arr)):
                arr[a] = greatest_arr[a]
        arr[-1] = -1
        return arr