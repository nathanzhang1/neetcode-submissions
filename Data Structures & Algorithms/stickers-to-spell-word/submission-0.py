class Solution:
    def minStickers(self, stickers: list[str], target: str) -> int:
        stickCount = []     # List of sticker -> ch count

        for i, s in enumerate(stickers):
            stickCount.append({})
            for ch in s:
                if ch not in stickCount[i]:
                    stickCount[i][ch] = 0
                stickCount[i][ch] += 1
        
        dp = {}     # Subsequence -> min stickers needed

        def dfs(target, sticker):
            if target in dp:
                return dp[target]

            # 1 = using a sticker in this call
            res = 1 if sticker else 0
            remainingTarget = ""

            # Cross off each ch we use in cur sticker, if we can't find a ch we need keep track of it
            for ch in target:
                if ch in sticker and sticker[ch] > 0:
                    sticker[ch] -= 1
                else:
                    remainingTarget += ch
            
            # Still more chars to find
            if remainingTarget:
                # How many more stickers do we need to complete remaining subsequence
                need = float('inf') 

                # Try a new sticker if it has the first ch we need
                for s in stickCount:
                    if remainingTarget[0] not in s:
                        continue
                    
                    # s is a hash map that we modify -> need to use copy()
                    need = min(need, dfs(remainingTarget, s.copy()))
                
                dp[remainingTarget] = need
                res += need     # Original sticker used + more stickers needed
            
            return res

        res = dfs(target, {})   # Don't know what first sticker needs to be
        
        return res if res != float('inf') else -1