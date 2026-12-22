'''
Intuition 
Could build a new string and compare it to its own reverse. Rather,
Put one pointer at each end and move them inward, comparing as you go. 
Characters that are not alphanumeric are skipped in place. 
Any mismatch means that it is not a palindrome. 
If the pointers meet, every pair matched.
Preferred: O(1) extra space, and it works on the original string.

Time: O(n), each character visited at most once.    Space: O(1)
Trace below: s = "A b,a"  ->  True
              indices: 0='A' 1=' ' 2='b' 3=',' 4='a'
'''
class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1    # left and right ends

        # l < r: stop when the pointers meet or cross. A middle char
        # (l == r) has nothing to compare against, so it never matters. 
        while l < r:
            # skip non-alphanumeric from each side
            # l < r/r > 1 guards stop a pointer from running past the other.
            while l < r and not self.alphaNum(s[l]):
                l += 1
            while r > l and not self.alphaNum(s[r]):
                r -= 1
            # Both now point at valid chars (or each other). 
            # Compare ignoring case.
            if s[l].lower() != s[r].lower():
                return False
            l, r = l + 1, r - 1 # pair matched, move both inward

        # Round 1: l=0 'A', r=4 'a' -> both valid. 'a' == 'a' -> l=1, r=3
        # Round 2: l=1 ' ' skip -> l=2 'b'
        #          r=3 ',' skip -> r=2 (r > l is now False, so stop)
        #          s[2] vs s[2]: 'b' == 'b'
        # l < r False -> loop ends
        return True


    def alphaNum(self, c):
        # ord() gives a character's numeric code. 
        # Letters and digits each sit in a continuous range. 
        return (ord('A') <= ord(c) <= ord('Z') or
                ord('a') <= ord(c) <= ord('z') or
                ord('0') <= ord(c) <= ord('9'))