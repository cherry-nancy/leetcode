class Solution:
    def intToRoman(self, num: int) -> str:
        symList = [
            (1000, "M"),
            (900, "CM"),
            (500, "D"),
            (400, "CD"),
            (100, "C"),
            (90, "XC"),
            (50, "L"),
            (40, "XL"),
            (10, "X"),
            (9, "IX"),
            (5, "V"),
            (4, "IV"),
            (1, "I")
        ]

        result = []

        for value, symbol in symList:
            while num >= value:
                result.append(symbol)
                num -= value

        return "".join(result)
    
# TC: O(1) The symList containst exactly 13 elements, the input is contrained, a valid
# Roman numeral contains at most 15 characters within this range. Therefore, the total number of iterations is 
# bounded by a constant.
# SC: O(1): both the mapping and the result list have a constant maximum size.
