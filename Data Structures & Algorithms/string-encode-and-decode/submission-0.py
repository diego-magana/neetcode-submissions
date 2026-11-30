'''
Intuition
Pack a list of strings into one string, then unpack it exactly.
Obstacle is that the string can contain any character, no delimeter is safe.
Joining ["a#b"] on # cannot be told apart for ["a", "b"].

Prefix each string with its length plus a "#" marker.
Length says exactly how many characters to take.
A # inside a string cannot confuse the decoder. 
The "#" marks where the length ends.
Lengths can have several digits ("10#...") so marker is essential 
to prevent ambiguity e.g. "12abc".

["hi", "a#b"] -> "2#hi3#a#b"

Time: O(n) where n is the total number of characters. 
Space: O(n) for the output. 
Trace: strs ["hi", "a#b"]
'''
class Solution:
    def encode(self, strs:List[str]) -> str:
        # Collect pieces in a list and join once at the end. 
        # Repeated string += can be O(n**2) 
        # b/c each += may copy the whole string so far.
        res = []
        for s in strs:
            res.append(str(len(s)))  # length as text: 2 -> "2"
            res.append("#")         # end of length marker
            res.append(s)           # raw string, unchanged
        # "hi"  -> ["2", "#", "hi"]
        # "a#b" -> ["2", "#", "hi", "3", "#", "a#b"]
        return "".join(res)         # "".join glues pieces 
        # -> "2#hi3#a#b"

    def decode(self, s:str) -> List[str]:
        # s = "2#hi3#a#b"
        #      012345678   (indices; len(s) = 9)
        res = []
        i = 0   # i always points at start of length

        while i < len(s):
            # Scan j forward from i to the "#" that ends the length.
            # Only the length digits are scanned here, not string content.
            j = i
            while s[j] != '#':
                j += 1
            # Digits are s[i:j] (j itself is the '#' and slice excludes the end)
            length = int(s[i:j])    # "2" -> 2; "10" -> 10
            # String starts right after the '#" ans spans 'length' chars.
            i = j + 1               # first char of string
            j = i + length          # one past its last character
            res.append(s[i:j])      # take it whole, whatever it contains.
            # Next length begins right where this string ended.
            i = j
        # Round 1: i=0. j scans s[0]="2" -> s[1]="#", stop at j=1
        #          length = int(s[0:1]) = 2
        #          i=2, j=4 -> s[2:4] = "hi"       res = ["hi"]        i=4
        # Round 2: i=4. j scans s[4]="3" -> s[5]="#", stop at j=5
        #          length = int(s[4:5]) = 3
        #          i=6, j=9 -> s[6:9] = "a#b"      res = ["hi", "a#b"] i=9
        #          (the "#" at index 7 is never scanned: it's inside the
        #           3 characters taken by length)
        # i=9 is not < 9, so the loop ends.
        # Edge case: empty string encodes "0#"; i == j and s[i:i] = "".            
        return res
        # -> ["hi", "a#b"]



