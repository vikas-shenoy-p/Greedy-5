class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        #Method 1 - Bottom up DP - TC O(m*n), SC O(m*n) - SAME AS REGULAR EXPRESSION PROBLEM - only diff * and ? dont need a cchar before it, here * matches any sequences of chars and ? matches any single char

        # m=len(s)
        # n=len(p)
        # dp=[[False for _ in range(n+1)] for _ in range(m+1)]
        # dp[0][0]=True #empty s matches empty p
        # for j in range(1,n+1): #first row: empty s can only match a pattern of all *s
        #     pchar=p[j-1]
        #     if pchar=='*':
        #         dp[0][j]=dp[0][j-1] #* matches empty, so same answer as the pattern without this *
        # for i in range(1,m+1):
        #     for j in range(1,n+1):
        #         pchar=p[j-1]
        #         if pchar!='*':
        #             if pchar=='?' or pchar==s[i-1]: #single char match ('?' matches any char): both move back by one
        #                 dp[i][j]=dp[i-1][j-1]
        #             #else: chars don't match, stays False
        #         else:
        #             zero=dp[i][j-1] #* matches empty: same s, pattern without the * (look LEFT)
        #             one=dp[i-1][j] #* eats s[i-1]: one less char of s, * still available to eat more (look UP)
        #             dp[i][j]=zero or one #either case working is enough
        # return dp[-1][-1] #does all of s match all of p


        #Method 4 - Two pointers (greedy) - every * first tries to match 0 chars. If that fails later, go back to the * and try matching 1 char, then 2, then 3... until the rest of the pattern fits
        #TC O(m*n) worst case => restarts are at most m (sstar only moves forward through s), and after each restart
        #   a long stretch of p can match before failing again -> up to n steps per restart. eg: s="aaaa", p="*aaab"
        #   Usually close to O(m+n) => with no restarts sp walks s once (m) and pp walks p once (n); if a restart
        #   fails right away it costs O(1), so at most m extra steps. eg: s="xxxxxb", p="*b"
        #SC O(1) - just 4 pointers

        sl=len(s)
        pl=len(p)
        pp=sp=0 #iterate over the 2 strings
        pstar=-1 #index of the last * seen in p, -1 = none yet
        sstar=-1 #position in s right after what the * has eaten so far 

        while sp<sl:
            if pp<pl and (s[sp]==p[pp] or p[pp]=='?'): #normal match ('?' matches any char): move both
                sp+=1
                pp+=1
            elif pp<pl and p[pp]=='*': #found a *: try it with 0 chars first
                pstar=pp
                pp+=1 #it matches 0 chars intially
                sstar=sp #remember where s was, so we can come back and give the * more chars
            elif pstar==-1: #mismatch and no * to fall back on -> can't match
                return False
            else: #mismatch: the current number of chars for the * didn't work
                sstar+=1 #go back to the * and let it match one more char (0 -> 1 -> 2 -> ...)
                sp=sstar #s resumes right after the chars the * has eaten (the +1 already happened above)
                pp=pstar+1 #pattern restarts right after the * (pstar points AT the *, so +1 to skip it)
        while pp<pl: #s is used up, so leftover p must match empty -> only *s can do that
            if p[pp]!='*': return False #a letter or '?' needs a char of s, none left
            pp+=1
        return True
