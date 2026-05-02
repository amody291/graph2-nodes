class Graph:
    def __init__(self,n):
        self.n = n 
        self.adj = [[]*n for i in range(n)]
    def create_edge(self,x,y):
        self.adj[x-1].append(y-1)
        self.adj[y-1].append(x-1)
    def bfs(self,source):
        visited = [False]*self.n
        res = []
        que = []
        que.append(source)
        visited[source]=True
        while len(que) > 0:
            v = que.pop(0)
            res.append(v)
            for i in self.adj[v]:
                if visited[i] == False: 
                    que.append(i)
                    visited[i] = True
        return res 
    def count(self):
        for i,v in enumerate(self.adj):
            print(f"total neighbors of {i+1} are {len(v)} -> {v} ")
        print()
    def dfsutil(self,source,visited,res):
        res.append(source+1)
        visited[source] = True
        for i in self.adj[source]:
            if visited[i] == False:
                self.dfsutil(i,visited,res)
    def dfs(self,source):
        source-=1
        visited = [False]*self.n
        res = []
        self.dfsutil(source,visited,res)
        return res

G = Graph(5) 
print(G.adj)
G.create_edge(1,2)
G.create_edge(2,4)
G.create_edge(1,3)
G.create_edge(1,5)
G.create_edge(3,4)
G.create_edge(3,5)
print(G.bfs(4))
print(G.adj)
G.count()
print(G.dfs(2))



