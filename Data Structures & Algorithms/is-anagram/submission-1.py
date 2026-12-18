class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t): 
            return False 
        my_map1 = {}
        my_map2 = {}
        for char in s:
            my_map1[char] = my_map1.get(char, 0)+1
        for char in t:
            my_map2[char] = my_map2.get(char, 0)+1
        if my_map1 == my_map2:
            return True
        return False 
