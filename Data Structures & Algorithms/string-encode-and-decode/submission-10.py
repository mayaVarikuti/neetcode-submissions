class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""

        for s in strs:
            encoded_string += str(len(s)) + "#" + s

        print (encoded_string)
        return encoded_string

    def decode(self, s: str) -> List[str]:
        i = 0

        arr = []
        while i < len(s):
            size = int(s[i])

            if (len(s) > 2 and (s[i+1] != '#') and s[i + 2].isdigit()):
                size = size * 100 + int(s[i+1]) * 10 + int(s[i+2])
                arr.append(s[(i + 4):(i + 4 + size)])
                i += size + 4
            elif ((s[i + 1].isdigit())):
                size = size * 10 + int(s[i+1])
                arr.append(s[(i + 3):(i + 3 + size)])
                i += size + 3
            else:
                arr.append(s[(i + 2):(i + 2 + size)])
                i += size + 2

        return arr
