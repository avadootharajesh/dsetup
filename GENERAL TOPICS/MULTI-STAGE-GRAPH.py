'''

Multi stage graph


'''

def multistagegraph(graph, start, end, startnode, endnode):
    # 2 approaches
    # 1. using forward method : from end to start traversal and start to end evaluation
    # 2. using backward method : from start to end traversal and end to start evaluation
    
    
    def approach1():
        
        dist = [float('inf')] * (endnode+1)
        # dist[end] = 0
        
        parent = [-1] * (endnode+1)
        parent[end] = end
        
        path = []
        
        for i in range(end, start-1, -1):
            # print(i)
            for node, edges in graph[i].items():
                # print(node, edges)
                for parentnode, weight in edges:
                    # print(parentnode, weight)
                    if dist[node] > weight:
                        dist[node] = weight
                        parent[node] = parentnode
                        
                        # print(dist)
                        # print(parent)
                        
        if dist[start] == float('inf'): return [-1]
        finaldist = dist[start]
        
        cost = 0
        path.append(endnode)
        
        curr = parent[endnode]
        cost += dist[endnode]
        
        while curr != startnode:
            path.append(curr)
            cost += dist[curr]
            curr = parent[curr]
        
        path.append(startnode)
        
        cost += dist[startnode]
        path.reverse()
        
        # print(cost, path)
    
    approach1()
    
    def approach2():
        
        dist = [float('inf')] * (endnode+1)
        # dist[start] = 0
        
        parent = [-1] * (endnode+1)
        parent[start] = start
        
        path = []
        
        for i in range(start, end+1):
            # print(i)
            for node, edges in graph[i].items():
                # print(node, edges)
                for parentnode, weight in edges:
                    # print(parentnode, weight)
                    if dist[node] > weight:
                        dist[node] = weight
                        parent[node] = parentnode
                        
                        # print(dist)
                        # print(parent)
                        
        if dist[end] == float('inf'): return [-1]
        # finaldist = dist[end]
        
        cost = 0
        path.append(endnode)
        cost += dist[endnode]
        
        curr = parent[endnode]
        
        while curr != startnode:
            path.append(curr)
            cost += dist[curr]
            curr = parent[curr]
        
        path.append(startnode)
        
        cost += dist[startnode]
        path.reverse()
        
        # print(dist)
        # print(parent)
        
        print(cost, path)
        
    approach2()


def test():
    
    # stage : {
        # node : [(parent, weight), ...]
    # }
    stagegraph = {
        0 : {
            0 : [(0, 0)]
        },
        1 : {
            1 : [(0, 1)],
            2 : [(0, 2)],
            3 : [(0, 5)]
        },
        2 : {
            4 : [(1, 4), (2, 9)],
            5 : [(1, 11), (2, 5)],
            6 : [(2, 16), (3, 2)]
        },
        3 : {
            7 : [(4, 18), (5, 13), (6, 2)],
        }
    }
    startlevel = 0
    endlevel = 3
    
    startnode = 0
    endnode = 7
    
    multistagegraph(stagegraph, startlevel, endlevel, startnode, endnode)
    
    
test()