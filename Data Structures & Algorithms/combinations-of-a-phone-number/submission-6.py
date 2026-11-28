class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        dic = {"2": "abc", "3": "def","4": "ghi","5": "jkl","6": "mno","7": "pqrs","8": set("tuv"),"9": set("wxyz")}
        output = []
        def bt(i,tmp):
            if i == len(digits):
                if not tmp:
                    return
                output.append("".join(tmp[:]))
                return
            for ch in dic[digits[i]]:
                tmp.append(ch)
                bt(i+1,tmp)
                tmp.pop()

        bt(0,[])

        return output