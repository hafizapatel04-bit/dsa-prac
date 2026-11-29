# -*- coding: utf-8 -*-
"""
Created on Wed May 13 00:56:36 2026

@author: anamp
"""

graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

# BFS Function
def bfs(graph, start):

    visited = []
    queue = []

    visited.append(start)
    queue.append(start)

    print("\nBFS Traversal:")

    while queue:

        node = queue.pop(0)

        print(node,end=" ")

        for neighbour in graph[node]:

            if neighbour not in visited:

                visited.append(neighbour)
                queue.append(neighbour)


# DFS Function using Recursion
def dfs(graph, node, visited):

    if node not in visited:

        print(node, end=" ")

        visited.append(node)

        for neighbour in graph[node]:

            dfs(graph, neighbour, visited)


# Calling BFS
bfs(graph, 'A')

# Calling DFS
print("\n\nDFS Traversal:")

visited = []

dfs(graph, 'A', visited)