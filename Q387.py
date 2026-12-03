class Solution:
    def firstUniqChar(self, s: str) -> int:
        letters = list(s)
        for index,char in enumerate(letters):
            count =0
            for letter in letters:
                if char==letter:
                    count+=1
            if count==1:
                return index
        return -1
