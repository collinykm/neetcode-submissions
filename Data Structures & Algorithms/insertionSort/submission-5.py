# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        if(len(pairs)) == 0:
            return pairs
        if len(pairs) == 1:
            return [pairs]
        sorted = []
        sorted.append(pairs)

        for i in range(1, len(pairs)):
            last_sort = sorted[i-1].copy()
            element = Pair(last_sort[i].key, last_sort[i].value)
            for j in range(i):
                if element.key < last_sort[j].key:
                    last_sort.insert(j, element)
                    last_sort.pop(i+1)
                    break
            sorted.append(last_sort)
        return sorted



        