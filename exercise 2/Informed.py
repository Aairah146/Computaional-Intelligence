class Graph:
    def __init__(self):
        self.adj = {}

    def add_node(self, node):
        if node not in self.adj:
            self.adj[node] = []
            print("Node added")
        else:
            print("Node already exists")

    def delete_node(self, node):
        if node in self.adj:
            for i in self.adj:
                self.adj[i] = [x for x in self.adj[i] if x[0] != node]
            del self.adj[node]
            print("Node deleted")
        else:
            print("Node not found")

    def add_edge(self, n1, n2, cost):
        if n1 in self.adj and n2 in self.adj:
            self.adj[n1].append((n2, cost))
            self.adj[n2].append((n1, cost))
            print("Edge added")
        else:
            print("Both nodes must exist")

    def delete_edge(self, n1, n2):
        if n1 in self.adj and n2 in self.adj:
            self.adj[n1] = [x for x in self.adj[n1] if x[0] != n2]
            self.adj[n2] = [x for x in self.adj[n2] if x[0] != n1]
            print("Edge deleted")
        else:
            print("Nodes not found")

    def display(self):
        print("\nAdjacency List:")
        for i in self.adj:
            print(i, "->", self.adj[i])

def bfs(graph, start, goal):
    if start not in graph.adj or goal not in graph.adj:
        print("Start or Goal node not found")
        return
    visited = []
    fringe = []
    print("\nBFS Traversal Steps ")
    fringe.append(start)
    while fringe:
        current = fringe.pop(0)
        print("\nDequeue:", current)
        if current not in visited:
            visited.append(current)
            print("Visited:", visited)
            if current == goal:
                print("\nGoal node", goal, "found!")
                print("Final Visited Order:", visited)
                return
            for i, _ in graph.adj[current]:
                if i not in visited and i not in fringe:
                    fringe.append(i)
                    print("Enqueue:", i)
            print("Fringe:", fringe)
    print("\nGoal not found")
    print("Visited order:", visited)

def dfs(graph, start, goal):
    if start not in graph.adj or goal not in graph.adj:
        print("Start or Goal node not found")
        return
    visited = []
    stack = [start]
    print("\nDFS Traversal Steps ")
    while stack:
        current = stack.pop()
        print("Pop:", current)
        if current not in visited:
            visited.append(current)
            print("Visited:", visited)
            if current == goal:
                print("\nGoal found")
                print("Visited order:", visited)
                return
            neighbors = []
            for i, _ in graph.adj[current]:
                if i not in visited:
                    neighbors.append(i)
            stack.extend(reversed(neighbors))
            print("Stack:", stack)
    print("\nGoal not found")
    print("Visited order:", visited)

def ucs(graph, start, goal):
    visited = []
    queue = [(start, 0, [start])]
    fringe = [start]
    print("Initial fringe:", fringe)

    while queue:
        min_index = 0
        for i in range(len(queue)):
            if queue[i][1] < queue[min_index][1]:
                min_index = i
        current, cost, path = queue.pop(min_index)
        print(current)
        if current == goal:
            print("Goal node found!")
            print("Visited nodes:", visited + [current])
            print("Final path:", path)
            print("Total cost:", cost)
            return
        if current not in visited:
            visited.append(current)
            for i, c in graph.adj[current]:
                if i not in visited:
                    queue.append((i, cost + c, path + [i]))
                    fringe.append(i)
        print("Fringe after processing node", current, ":", fringe)

    print("Goal node not found!")
    print("Visited:", visited)



graph = Graph()

n = int(input("Enter number of nodes: "))
for _ in range(n):
    graph.add_node(input("Enter node: "))

e = int(input("Enter number of edges: "))
for _ in range(e):
    n1 = input("Enter node 1: ")
    n2 = input("Enter node 2: ")
    cost = int(input("Enter cost: "))
    graph.add_edge(n1, n2, cost)

while True:
    print("\n1. Add Node")
    print("2. Delete Node")
    print("3. Add Edge")
    print("4. Delete Edge")
    print("5. Display Adjacency list")
    print("6. BFS")
    print("7. DFS")
    print("8. UCS")
    print("9. Exit")
    ch = int(input("Enter choice: "))
    if ch == 1:
        graph.add_node(input("Enter node: "))
    elif ch == 2:
        graph.delete_node(input("Enter node: "))
    elif ch == 3:
        n1 = input("Enter node 1: ")
        n2 = input("Enter node 2: ")
        cost = int(input("Enter cost: "))
        graph.add_edge(n1, n2, cost)
    elif ch == 4:
        graph.delete_edge(input("Enter node 1: "), input("Enter node 2: "))
    elif ch == 5:
        graph.display()
    elif ch == 6:
        bfs(graph, input("Start node: "), input("Goal node: "))
    elif ch == 7:
        dfs(graph, input("Start node: "), input("Goal node: "))
    elif ch == 8:
        ucs(graph, input("Start node: "), input("Goal node: "))
    elif ch == 9:
        print("Exiting...")
        break
    else:
        print("Invalid choice")

# ----------------- GRAPH CLASS -----------------
class Graph:
    def __init__(self):
        self.adj = {}
        self.h = {}

    def add_node(self, node, heuristic):
        if node not in self.adj:
            self.adj[node] = []
            self.h[node] = heuristic
            print("Node added")
        else:
            print("Node already exists")

    def add_edge(self, n1, n2, cost):
        if n1 in self.adj and n2 in self.adj:
            self.adj[n1].append((n2, cost))
            self.adj[n2].append((n1, cost))
            print("Edge added")
        else:
            print("Invalid nodes")

    def delete_edge(self, n1, n2):
        if n1 in self.adj and n2 in self.adj:
            self.adj[n1] = [e for e in self.adj[n1] if e[0] != n2]
            self.adj[n2] = [e for e in self.adj[n2] if e[0] != n1]
            print("Edge deleted")
        else:
            print("Invalid nodes")

    def delete_node(self, node):
        if node in self.adj:
            del self.adj[node]
            del self.h[node]
            for n in self.adj:
                self.adj[n] = [e for e in self.adj[n] if e[0] != node]
            print("Node deleted")
        else:
            print("Node not found")

    def display_graph(self):
        print("\nGraph (Adjacency List):")
        for node in self.adj:
            print(node, "->", self.adj[node])

    def display_heuristics(self):
        print("\nHeuristic Values:")
        for node in self.h:
            print(node, ":", self.h[node])


# ----------------- A* SEARCH WITH BACKTRACKING -----------------
def astar(graph, start, goal):
    open_list = [(graph.h[start], start, [start], 0)]
    closed = set()
    explored_paths = []

    while open_list:
        open_list.sort()
        f, current, path, g = open_list.pop(0)

        explored_paths.append((path, g, f))

        if current == goal:
            return path, g, explored_paths

        closed.add(current)

        for neighbor, cost in graph.adj[current]:
            if neighbor not in closed:
                new_g = g + cost
                new_f = new_g + graph.h[neighbor]
                open_list.append((new_f, neighbor, path + [neighbor], new_g))

    return None, None, explored_paths


# ----------------- MAIN PROGRAM -----------------
graph = Graph()

# ----- INITIAL NODE INPUT -----
n = int(input("Enter number of nodes: "))
for i in range(n):
    node = input(f"Enter node {i+1} name: ")
    h = int(input(f"Enter heuristic value for {node}: "))
    graph.add_node(node, h)

# ----- PRINT MENU ONCE -----
print("\nMENU")
print("1. Add Node")
print("2. Add Edge")
print("3. Delete Edge")
print("4. Delete Node")
print("5. Display Graph")
print("6. Display Heuristics")
print("7. A* Search")
print("8. Exit")

# ----- LOOP -----
while True:
    ch = int(input("\nEnter option: "))

    if ch == 1:
        node = input("Enter node name: ")
        h = int(input("Enter heuristic value: "))
        graph.add_node(node, h)

    elif ch == 2:
        n1 = input("Enter first node: ")
        n2 = input("Enter second node: ")
        cost = int(input("Enter edge cost: "))
        graph.add_edge(n1, n2, cost)

    elif ch == 3:
        n1 = input("Enter first node: ")
        n2 = input("Enter second node: ")
        graph.delete_edge(n1, n2)

    elif ch == 4:
        node = input("Enter node to delete: ")
        graph.delete_node(node)

    elif ch == 5:
        graph.display_graph()

    elif ch == 6:
        graph.display_heuristics()

    elif ch == 7:
        start = input("Enter start node: ")
        goal = input("Enter goal node: ")

        path, cost, explored = astar(graph, start, goal)

        print("\nBacktracked / Explored Paths:")
        for p, g, f in explored:
            print("Path:", " -> ".join(p), "| g =", g, "| f =", f)

        if path:
            print("\nBest Path (A* Result):")
            print(" -> ".join(path))
            print("Total Cost:", cost)
        else:
            print("Goal not reachable")

    elif ch == 8:
        print("Program ended")
        break