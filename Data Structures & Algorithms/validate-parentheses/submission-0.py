class Solution:
    def isValid(self, s: str) -> bool:
        slack =[]
        close = {")":"(","]":"[","}":"{"}
        for c in s:
            if c in close:
                if slack and slack[-1]==close[c]:
                    slack.pop()
                else:
                    return False
            else:
                slack.append(c)
        return len(slack)==0