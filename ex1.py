from collections import deque
#bfs
def bfs_search(graph, start, end):
    if start not in graph or end not in graph:
        return [] , -1#无效起始
    
    path = []
    #请在以下区域完成BFS算法的代码，求解路径path
    queue = deque([(start, [start])])
    visited = set([start])

    while queue:
        current, path_so_far = queue.popleft()
        if current == end:
            path = path_so_far
            break
        for neighbor in graph[current]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, path_so_far + [neighbor]))

    return path, len(path)-1

#dfs
def dfs_search(graph, start, end):
    if start not in graph or end not in graph:
        return [], -1#无效起始
    path = []
    #请在以下区域完成DFS算法的代码，求解路径path
    stack = [(start, [start])]
    visited = set([start])
    while stack:
        current, path_so_far = stack.pop()
        if current == end:
            path = path_so_far
            break
        for neighbor in reversed(graph[current]):
            if neighbor not in visited:
                visited.add(neighbor)
                stack.append((neighbor, path_so_far + [neighbor]))


    return path, len(path)-1

# 含环图的邻接表
cyclic_graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D'],  # A-B-A 形成环
    'C': ['A', 'D', 'F'],
    'D': ['B', 'C', 'E'],
    'E': ['D', 'F'],
    'F': ['C', 'E']
}

# 测试 BFS
path, dist = bfs_search(cyclic_graph, 'A', 'F')
print(f"路径: {path}, 距离: {dist}")
# 测试 DFS
path, dist = dfs_search(cyclic_graph, 'A', 'F')
print(f"路径: {path}, 距离: {dist}")
