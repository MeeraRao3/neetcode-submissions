class Solution:

    def encode(self, strs: List[str]) -> str:

        enc = ""

        for i in strs:
            l=len(i)
            l = str(l)
            enc += l
            enc += '#'
            for x in i:
                enc += x

            # print(enc)

        # enc = str(enc)
        return enc

    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        p = ''
        k =0
        while k < len(s):
            i = k
            p = ''
            while s[i]!='#':
                # print(s[i])
                p += s[i]
                i+=1

            q = int(p)
            word = ''
            for x in range(i+1,q+i+1):
                word+=s[x]

            # print(word)

            res.append(word)

            k = i+q+1

        return res
