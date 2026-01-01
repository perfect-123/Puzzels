#This is my last written code of the Year 2025. Happy New Year 2026 to all!

def dfs(graph, start):
    visited = set()

    def visit(node):
        visited.add(node)
        print("visited:", node)

        for neighbor in graph[node]:
            if neighbor not in visited:
                visit(neighbor)
        print("backtracked from:", node)
    visit(start)
    return visited


# Create the graph from the GeeksforGeeks example
graph = {
    0: [1, 2],
    1: [0, 2],
    2: [0, 1, 3, 4],
    3: [2],
    4: [2]
}

# Run DFS starting from node 0
print("DFS traversal:")
visited = dfs(graph, 0)
print("\nAll visited nodes:", visited)
