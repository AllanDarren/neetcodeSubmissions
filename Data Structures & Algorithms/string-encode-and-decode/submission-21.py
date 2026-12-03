class Solution:

    def encode(self, strs: List[str]) -> str:
        encode = ""
        for str in strs:
            encode += str
            encode += "€"
        return encode

    def decode(self, s: str) -> List[str]:
        vector = []
        mot = ""
        for char in s :
            if char != "€":
                mot += char
            if char == "€": 
                vector.append(mot)
                mot = "" 
            
        return vector 


