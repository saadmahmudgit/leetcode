class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0:
            return False
        else:
            x=list(str(x))
            for index,dig in enumerate(x):
                opposite_index = len(x) - index -1
                if x[index]==x[opposite_index]:
                    pass
                else:
                    return False
            return True

