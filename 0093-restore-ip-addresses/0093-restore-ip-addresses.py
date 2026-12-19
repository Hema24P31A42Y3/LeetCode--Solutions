class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        res = []
        
        def backtrack(start, parts):
            # 4 parts ayipoyayi
            if len(parts) == 4:
                if start == len(s):
                    res.append(".".join(parts))
                return
            
            # 1 digit, 2 digit, 3 digit try chey
            for length in range(1, 4):
                if start + length > len(s):
                    break
                
                part = s[start:start+length]
                
                # leading zero undakudadhu
                if len(part) > 1 and part[0] == '0':
                    break
                
                # 255 kante ekkuva undakudadhu
                if int(part) > 255:
                    break
                
                parts.append(part)
                backtrack(start + length, parts)
                parts.pop()
        
        backtrack(0, [])
        return res