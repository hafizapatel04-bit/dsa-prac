# -*- coding: utf-8 -*-
"""
Created on Wed May 13 21:04:26 2026

@author: anamp
"""

graph = {
    'A': [('B', 1), ('C', 3)],
    'B': [('D', 3), ('E', 1)],
    'C': [('F', 5)],
    'D': [],
    'E': [('G', 2)],
    'F': [],
    'G': []
}

heuristic = {
    'A': 6,
    'B': 4,
    'C': 5,
    'D': 3,
    'E': 2,
    'F': 6,
    'G': 0
}

open_list = ['A']
closed_list = []

g = {'A': 0}

parent = {'A': 'A'}

goal = 'G'

while open_list:

    current = open_list[0]

    for node in open_list:

        if g[node] + heuristic[node] < g[current] + heuristic[current]:

            current = node

    if current == goal:
        break

    for neighbour, cost in graph[current]:

        if neighbour not in open_list and neighbour not in closed_list:

            open_list.append(neighbour)

            parent[neighbour] = current

            g[neighbour] = g[current] + cost

    open_list.remove(current)

    closed_list.append(current)

print("Path found:")

path = []

while parent[current] != current:

    path.append(current)

    current = parent[current]

path.append('A')

path.reverse()

print(path)