class Solution:
    def isPalindrome(self, s: str) -> bool:

        squashedS = ""
        for i in range(len(s)):
            letter = s[i].lower()
            print(ord(" "))
            if (97 <= ord(letter) <=122) or (48 <= ord(letter) <=57):
                squashedS += letter


        i = 0
        j = len(squashedS) - 1

        while j > i :
            if squashedS[j] != squashedS[i]:
                return False
            
            j -= 1
            i += 1
        
        return True

        
        