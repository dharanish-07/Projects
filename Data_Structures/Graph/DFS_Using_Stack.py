def dfs(matrix,start):
    stack=[start]
    visited=[]
    while stack:
        node =stack.pop()
        if node not in visited:
            visited.append(node)
        for i in range(len(matrix)):
            if matrix[node][i]==1 and i not in visited:
                stack.append(i)
    return visited
