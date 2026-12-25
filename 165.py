class Solution:
    def findLeaves(self, root: Optional[TreeNode]) -> list[list[int]]:
        #TC O(n), SC O(h) recursion (excluding output)
        res=[]

        def dfs(node): #returns height: leaf = 0, parent = 1 + max(children)
            #base
            if not node:
                return -1 #so a leaf gets 1 + max(-1, -1) = 0
            #logic
            left=dfs(node.left) #get left children's height
            right=dfs(node.right) #get right children's height
            height=1+max(left,right) #then ehight is max of 2 children+1
            if height==len(res): #first node at this height, add an empty list for it
                res.append([])
            res[height].append(node.val) #add the node to res at the index height
            return height#always send heihgt upwards

        dfs(root)
        return res
