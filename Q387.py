class Solution:
    def firstUniqChar(self, s: str) -> int:
        letters = list(s)
        dict={}
        map=[]

        for index,char in enumerate(letters): # iterate over the letters
            if ord(char) in dict.keys():
                dict[ord(char)] += 1 # increment the dict counter
            else:
                dict[ord(char)] = 1
            map.append((ord(char),index)) # create a list of pairs of (character code: index) to search up later

        for tupl in map:
            count = dict[tupl[0]] 
            if count > 1:
                pass
            elif dict[tupl[0]]==1:
                return tupl[1] # return the index for that character code from tuple pair list
        return -1
