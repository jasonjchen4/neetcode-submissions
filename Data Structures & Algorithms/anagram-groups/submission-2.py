class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        my_dict = defaultdict(list)
        for s in strs:
            alist = [0]*26
            for char in list(s):
                alist[ord(char)-ord("a")]+=1
            my_dict[tuple(alist)].append(s)
        return list(my_dict.values())

        