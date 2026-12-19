class Solution:

    def encode(self, strs: List[str]) -> str:
        output = str(len(strs))+"."
        for s in strs:
            output +=str(len(s))+"."
        for s in strs: 
            output +=s
        return output
    def decode(self, s: str) -> List[str]:
        output =[]
        lengths = []
        counter = 0 
        while (s[counter]!="."):
            counter+=1
        num = int(s[0:counter])
        counter+=1
        for i in range(num):
            temp = counter
            while(s[temp] != "."):
                temp+=1
            lengths.append(int(s[counter:temp]))
            counter = temp+1
        for j in range(num):
            if (lengths[j]==0):
                output.append("")
            else:
                output.append(s[counter:counter+int(lengths[j])])
                counter = counter+int(lengths[j])
        return output 