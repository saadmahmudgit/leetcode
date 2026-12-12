class Solution:
    def romanToInt(self, s: str) -> int:
        number=[]
        sum=0
        values = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000
}
        for index,numeral in enumerate(s):
            value = values[numeral]
            number.append(values[numeral])
            # if its first one, just add the value, and init previous value
            if index == 0:
                sum += values[numeral]
                prev_value = value
            # if the one on the left is smaller, subtract the left one out x2
            if index > 0: # only check after first one
                if value > prev_value:
                    sum -= prev_value*2
                    sum += value
                else: # else, just add its value
                    sum += value
                prev_value = value # replace old prev value
        return sum
