class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        map={}
        for i in arr:
            map[i]= map.get(i,0)+1
        seen=set()
        for i in map.values():
            if i in seen:
                return False
            seen.add(i)

        return True
