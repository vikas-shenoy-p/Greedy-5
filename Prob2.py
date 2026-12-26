class Solution:
    def assignBikes(self, workers: list[list[int]], bikes: list[list[int]]) -> list[int]:
        #Method 1 - Be Greedy and assign smallest distance ones, Bucket sort on distance 
        # TC O(M*N), SC O(M*N)
        m=len(workers)
        n=len(bikes)

        mindist=float('inf')
        maxdist=0
        buckets={} 
        for i in range(m): #worker being outer loop solves the case when dist is same and we need assign lower index worker 1st
            for j in range(n):
                dist=abs(workers[i][0]-bikes[j][0])+abs(workers[i][1]-bikes[j][1]) #we need to calculate all the pairs and then decide, we cant do calc dist for 1 worker assigna dn tehn go to next
                buckets.setdefault(dist,[]).append((i,j)) #so, do the calc and add to a map based on dist
                mindist=min(mindist,dist)
                maxdist=max(maxdist,dist)

        res=[-1 for _ in range(m)] #res[i] = bike assigned to worker i
        bikeTaken=[False for _ in range(n)]
        assigned=0

        #Can do a heapsport -> NlogN instead do a bucket sort by iterating from min to max
        for d in range(mindist,maxdist+1): #go through distances from smallest to largest and do
            if d not in buckets:
                continue
            for i,j in buckets[d]:
                if res[i]==-1 and not bikeTaken[j]: #both worker and bike are free -> assign
                    res[i]=j
                    bikeTaken[j]=True
                    assigned+=1
                    if assigned==m: #every worker has a bike, done
                        return res
        return res
