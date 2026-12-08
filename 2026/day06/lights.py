#
#  Day 06 - lights
#

import re
from collections import defaultdict
#
# graph.py
#
import numpy as np
import heapq as heap
import copy
from collections import defaultdict

class Graph:
    def __init__(self, directed = True):
        self.vertices=[]
        self.edges=defaultdict()
        self.vertNames=defaultdict()
        self.directed = directed
        self.debug = False
    def __str__(self):
        self.print()
    def addedge(self, vertA, vertB, dist):
        if not vertA in self.vertices:
            self.vertices.append(vertA)
        if not vertB in self.vertices:
            self.vertices.append(vertB)
        self.edges[vertA, vertB] = dist
        if not self.directed:
            self.edges[vertB, vertA] = dist
    def  print(self):
        for v1 in self.vertices:
            for v2 in self.vertices:
                if v1 == v2: continue
                if (v1,v2) in self.edges:
                    print(v1, " --> ", v2, " : ", self.edges[(v1,v2)])
    def getmindistance(self, start, stop):
        if not start in self.vertices:
            print("ERROR - Starting point ", start, " is not a vertex")
            return -1
        if not stop in self.vertices:
            print("ERROR - End point ", stop, " is not a vertex")
            return -1
        visited = [False] * len(self.vertices)
        # don't have an Inf for integers - going to assume 1 trillion is large enough
        distance = defaultdict()
        q = []
        for v in self.vertices:
            distance[v] = 1000000000000
            heap.heappush(q, v)
        distance[start] = 0
        while q:
            current = q.pop()
            if (self.debug) : print(current, " ", distance[current])
            visited.append(current)
            for adjNode in self.vertices:
                #if adjNode in visited: continue
                if not (current, adjNode) in self.edges: continue
                newDist = distance[current] + self.edges[current, adjNode]
                if distance[adjNode] > newDist:
                    distance[adjNode] = newDist
                    if (self.debug) : print("***", current, " -> ", adjNode, " == ", newDist)
                    heap.heappush(q, adjNode)
        return distance[stop]
                
    def getmaxdistance(self, start, stop):
        if not start in self.vertices:
            print("ERROR - Starting point ", start, " is not a vertex")
            return -1
        if not stop in self.vertices:
            print("ERROR - End point ", stop, " is not a vertex")
            return -1
        visited = [False] * len(self.vertices)
        distance = defaultdict()
        q = []
        for v in self.vertices:
            distance[v] = 0
            heap.heappush(q, v)
        distance[start] = 0
        while q:
            current = q.pop()
            if (self.debug) : print(current, " ", distance[current])
            visited.append(current)
            for adjNode in self.vertices:
                #if adjNode in visited: continue
                if not (current, adjNode) in self.edges: continue
                newDist = distance[current] + self.edges[current, adjNode]
                if distance[adjNode] < newDist:
                    distance[adjNode] = newDist
                    if (self.debug) : print("***", current, " -> ", adjNode, " == ", newDist)
                    heap.heappush(q, adjNode)
        return distance[stop]  

    # A Python Program to detect
    # cycle in an undirected graph

    def is_cyclic_util(self, v, visited, parent):
      
        # Mark the current node as visited
        visited[v] = True

        # Recur for all the vertices
        # adjacent to this vertex
        for i in self.adj[v]:
          
            # If an adjacent vertex is not visited,
            # then recur for that adjacent
            if not visited[i]:
                if is_cyclic_util(i, adj, visited, v):
                    return True
                  
            # If an adjacent vertex is visited and
            # is not parent of current vertex,
            # then there exists a cycle in the graph.
            elif i != parent:
                return True

        return False

    def is_cyclic(self):
        V = len(self.vertices)
        # Mark all the vertices as not visited
        visited = [False] * V

        # Call the recursive helper function
        # to detect cycle in different DFS trees
        for u in range(V):
          
            # Don't recur for u if it is already visited
            if not visited[u]:
                if self.is_cyclic_util(u, visited, -1):
                    return True

        return False

        
# A Python Program to detect
# cycle in an undirected graph

def is_cyclic_util(v, adj, visited, parent):
  
    # Mark the current node as visited
    visited[v] = True

    # Recur for all the vertices
    # adjacent to this vertex
    for i in adj[v]:
      
        # If an adjacent vertex is not visited,
        # then recur for that adjacent
        if not visited[i]:
            if is_cyclic_util(i, adj, visited, v):
                return True
              
        # If an adjacent vertex is visited and
        # is not parent of current vertex,
        # then there exists a cycle in the graph.
        elif i != parent:
            return True

    return False

def is_cyclic(V, adj):
  
    # Mark all the vertices as not visited
    visited = [False] * V

    # Call the recursive helper function
    # to detect cycle in different DFS trees
    for u in range(V):
      
        # Don't recur for u if it is already visited
        if not visited[u]:
            if is_cyclic_util(u, adj, visited, -1):
                return True

    return False

class grid():
    def __init__(self):
        self.grid = defaultdict(list)
        self.gridmain = defaultdict(list)
        self.graph = Graph(False)
        self.remcnt = 0

    def add(self, l1, l2):
        self.grid[l1].append(l2)
        self.grid[l2].append(l1)
        self.gridmain[l1].append(l2)
        self.gridmain[l2].append(l1)
        self.graph.addedge(l1, l2, 1)
        
    def path(self, a, b):
        return self.graph.getmindistance(a, b)
    def slope(self, a, b):
        dx = dy = 0
        minpath = 10000
        found, dx, dx = self.find(a, b)
    def outgrid(g):
        print("--------------------")
        print("Grid::")
        for i, a in g.items():
            if len(a) > 0:
                print(i, a)
    def out(self):
        self.outgrid(self.grid)
    def outmain(self):
        self.outgrid(self.gridmain)

    def remnode(self, a):
        alist = self.grid[a].copy()
        for b in alist:
            self.rem(a, b)

    def rem(self, a, b):
        #print("removing ", a, b)
        if b in self.grid[a]:
            self.grid[a].remove(b)
        if a in self.grid[b]:
            self.grid[b].remove(a)

    def solution(self):
        n4 = 0
        ni = 0
        allempty = True
        for i, a in self.grid.items():
            if len(a) > 0: allempty = False
            if len(a) == 4:
                n4 += 1
                ni = i
        
        if allempty: exit(1)
        if n4 == 1:
            return True, ni
        return False, -1
        
    def center(self):
        ris = []
        for i, a in self.grid.items():
            if len(a) == 0: continue
            if len(a) < 4:
                ris.append(i)
        #print("center: ris:: ", ris)
        self.remcnt += 1
        for i in ris: 
            #if (i == 1) or (i == 2) or (i == 3):
            #    print("Node ", i, " removed at step: ", self.remcnt)
            self.remnode(i)
        # for i, alist in ris:
            # print("center: i, alist:: ", i, alist, "  num: ", len(alist))
            # for b in alist:
                # print("b:", b, alist)
                # self.rem(i, b)
    def size(self):
        print("Size: ", len(self.grid), "  Rem Count: ", self.remcnt)
    
    def corners(self):
        fc = []
        for i, a in self.gridmain.items():
            if len(a) == 2:
                fc.append(i)
        for i in fc:
            print(i, self.gridmain[i])
        return fc 

def test():
    g = Graph()
    g.addedge((0, 1), (5, 3), 15)
    g.addedge((5, 3), (13, 5), 22)
    g.addedge((13, 5), (19, 13), 38)
    g.addedge((19, 13), (19, 19), 10)
    g.addedge((19, 19), (22, 21), 5)
    g.addedge((13, 5), (13, 13), 12)
    g.addedge((13, 13), (19, 13), 10)
    g.addedge((13, 13), (11, 21), 18)
    g.addedge((11, 21), (19, 19), 10)
    g.addedge((5, 3), (3, 11), 22)
    g.addedge((3, 11), (13, 13), 24)
    g.addedge((3, 11), (11, 21), 30)
    #g.print()

    print("Get min distance: ", g.getmindistance((0, 1), (22, 21)))
    print("Get max distance: ", g.getmaxdistance((0, 1), (22, 21)))


g = grid()

with open("data.txt", "r", encoding="utf-8") as file:
    while True:
        inline = file.readline().rstrip("\r\n")
        if len(inline) < 2: break
        vals = re.split(r"[,-]", inline)
        #print(vals)
        for i in range(1, len(vals)):
            g.add(int(vals[0]), int(vals[i]))

#g.out()
#print("------------------")
done = False
index = -1
while True:
    done, index = g.solution()
    if done: break
    #print("------------------")
    g.center()
    #g.out()

print("Part 1: ", index)

#
# find all possible values of x, y so that:
#     | a - x | + | b - y | = d
def abssolve(a, b, d):
    # a - x = +/- d  => x = a +/- d  (x in [a-d, a+d])
    # y = +/- (d - |a-x|) - b
    xy = []
    for x in range(a-d, a+d+1):
        py = d - abs(a - x) + b
        my = abs(a - x) - d + b
        xy.append((x, my))
        xy.append((x, py))
    return xy
    
def dist(p1, p2):
    return abs(p1[0]-p2[0]) + abs(p1[1]-p2[1])

def part2(mid):
    # 1 at (47, 30)
    # 2 at (29, 59)
    # 3 at (56, 35)
    x1 = 47
    y1 = 30
    x2 = 29
    y2 = 59
    x3 = 56
    y3 = 35
    # compute the minimal path between indeces 1, 2 and 3 to 2026
    p12026 = g.path(1, 2026)
    p22026 = g.path(2, 2026)
    p32026 = g.path(3, 2026)

    ##
    ## absolve will create ALL of the points that satisfy the
    ## manhattan distance equation
    ##

    # |x1 - a| + |y1 - b| = p12026
    ab1 = abssolve(x1, y1, p12026)
    
    # |x2 - a| + |y2 - b| = p22026
    ab2 = abssolve(x2, y2, p22026)

    # |x3 - a| + |y3 - b| = p32026
    ab3 = abssolve(x3, y3, p32026)
    
    # The solution of where 2026 lives is at the intersection of ab1, ab2 and ab3
    
    common = []
    for A in ab1:
        if A in ab2:
            common.append(A)
    print("Part 2: solution is one of these: points")
    for B in common:
        if B in ab3:
            print(B)
    # All were entered one at a time, until the solution was accepted


part2(index)

