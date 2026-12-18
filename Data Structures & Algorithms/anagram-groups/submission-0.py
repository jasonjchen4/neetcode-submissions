class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        my_dict = defaultdict(list)
        for s in strs:
            temp = "".join(sorted(s))
            my_dict[temp].append(s)
        output = []
        for key in my_dict.keys():
            output.append(my_dict[key])
        return output 