"""
===========================================================
UNIT 8 DISCUSSION: BREADTH-FIRST SEARCH (BFS)
===========================================================

STUDENT INSTRUCTIONS:

This assignment is designed to help you understand how graphs
are traversed using Breadth-First Search (BFS) and how this
applies to real-world systems (e.g., networks, routes,
social connections).

===========================================================
"""

from collections import deque
import time


# ---------------------------------------------------------------------
# Student-added helpers
# ---------------------------------------------------------------------
# Graphs in this file are adjacency lists: a dict that maps each node to
# a list of its neighbors. An undirected edge A-B is stored twice (B in
# A's list and A in B's list), so add_edge() does both sides at once.

def add_edge(graph, a, b, directed=False):
    """Add an edge a -> b (and b -> a unless directed). Creates nodes as needed."""
    graph.setdefault(a, [])
    graph.setdefault(b, [])
    if b not in graph[a]:
        graph[a].append(b)
    if not directed and a not in graph[b]:
        graph[b].append(a)


def display_graph(graph):
    """Print one line per node: the node and its neighbors."""
    if not graph:
        print("  (empty graph)")
        return
    width = max(len(str(node)) for node in graph)
    for node, neighbors in graph.items():
        listed = ", ".join(str(n) for n in neighbors) if neighbors else "(no neighbors)"
        print(f"  {str(node):<{width}} -> {listed}")


def bfs(graph, start):
    """
    TODO (Student):
    Implement Breadth-First Search (BFS).

    Requirements:
    - Use a queue to manage traversal order.
    - Track visited nodes to prevent revisiting nodes.
    - Visit nodes level by level.
    - Return the order in which nodes were visited.

    Add comments explaining:
    - Why a queue is used.
    - Why neighbors are added to the queue.
    - How BFS differs from depth-first traversal.
    """
    # Edge case: a start node that is not in the graph (this also covers
    # an empty graph). Return an empty order instead of raising KeyError.
    if start not in graph:
        return []

    # Why a queue: a queue is first-in, first-out. Every neighbor of the
    # start node goes in before any neighbor-of-a-neighbor, so they also
    # come out first. That is what makes BFS visit the graph level by
    # level (distance 1, then distance 2, and so on). deque.popleft() is
    # O(1); list.pop(0) would shift every element and is O(n).
    queue = deque([start])

    # Why a visited set: graphs can have cycles (A-B-C-A). Without it, BFS
    # would keep re-adding the same nodes forever. A set gives O(1)
    # membership checks.
    visited = {start}
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)

        # Why neighbors are added to the queue: they are the next level out.
        # They wait at the back of the line until every node on the current
        # level has been processed. A node is marked visited when it is
        # added (not when it is removed) so it can never be queued twice.
        # graph.get(..., []) protects against a neighbor that was listed
        # but never added as a key (a "dangling" edge).
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

    # How BFS differs from depth-first traversal: DFS uses a stack (or
    # recursion) instead of a queue, so it follows one path as far as it
    # can before backing up. BFS fans out evenly in rings around the
    # start. Both visit every reachable node once: O(V + E) time.
    return order


# ---------------------------------------------------------------------
# Student additions: BFS levels, shortest path, and DFS for comparison
# ---------------------------------------------------------------------

def bfs_levels(graph, start):
    """Return {node: distance in edges from start} for every reachable node."""
    if start not in graph:
        return {}
    distance = {start: 0}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph.get(node, []):
            if neighbor not in distance:
                # One edge farther than the node that discovered it.
                distance[neighbor] = distance[node] + 1
                queue.append(neighbor)
    return distance


def bfs_shortest_path(graph, start, goal):
    """
    Return the path with the fewest edges from start to goal, or None.

    BFS reaches each node for the first time along a shortest route (in an
    unweighted graph), so remembering who discovered each node ("parent")
    and walking those links back from the goal gives a shortest path.
    """
    if start not in graph or goal not in graph:
        return None
    parent = {start: None}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        if node == goal:
            # Walk back from goal to start, then reverse.
            path = []
            while node is not None:
                path.append(node)
                node = parent[node]
            return path[::-1]
        for neighbor in graph.get(node, []):
            if neighbor not in parent:
                parent[neighbor] = node
                queue.append(neighbor)
    return None  # goal is in a different connected piece of the graph


def dfs(graph, start):
    """
    Iterative depth-first search, for comparison with BFS.

    Same structure as bfs(), but a stack (list.pop() from the end) replaces
    the queue, so the most recently found node is explored next and the
    traversal dives down one branch before backing up. Neighbors are pushed
    in reverse so they are explored in the order they are listed.
    """
    if start not in graph:
        return []
    stack = [start]
    visited = set()
    order = []
    while stack:
        node = stack.pop()
        if node in visited:
            continue  # pushed twice by two different neighbors
        visited.add(node)
        order.append(node)
        for neighbor in reversed(graph.get(node, [])):
            if neighbor not in visited:
                stack.append(neighbor)
    return order


def dfs_path(graph, start, goal):
    """Return the first path DFS finds from start to goal (not always shortest)."""
    if start not in graph or goal not in graph:
        return None
    stack = [(start, [start])]
    visited = set()
    while stack:
        node, path = stack.pop()
        if node == goal:
            return path
        if node in visited:
            continue
        visited.add(node)
        for neighbor in reversed(graph.get(node, [])):
            if neighbor not in visited:
                stack.append((neighbor, path + [neighbor]))
    return None


def bfs_list_queue(graph, start):
    """BFS with a plain list as the queue (list.pop(0)), used only for timing."""
    if start not in graph:
        return []
    queue = [start]
    visited = {start}
    order = []
    while queue:
        node = queue.pop(0)  # O(n): every remaining item shifts left
        order.append(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order


def make_star(n):
    """Build a hub connected to n leaves. BFS from the hub queues all n at once."""
    star = {"hub": list(range(n))}
    for leaf in range(n):
        star[leaf] = ["hub"]
    return star


def make_grid(rows, cols):
    """Build a rows x cols grid graph (each cell linked to up/down/left/right)."""
    grid = {}
    for r in range(rows):
        for c in range(cols):
            grid[(r, c)] = []
            for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols:
                    grid[(r, c)].append((nr, nc))
    return grid


def print_levels(graph, start):
    """Group BFS results by distance so the level-by-level order is visible."""
    levels = {}
    for node, dist in bfs_levels(graph, start).items():
        levels.setdefault(dist, []).append(node)
    for dist in sorted(levels):
        print(f"  Level {dist}: {', '.join(levels[dist])}")


def main():
    print("=== UNIT 8: BREADTH-FIRST SEARCH ===")

    # ===============================
    # TODO (Student): CREATE A GRAPH
    # ===============================
    #
    # Requirements:
    # 1. Create a graph using an adjacency list.
    # 2. Include at least 6 nodes.
    # 3. Include multiple connections between nodes.
    # 4. Clearly display the graph structure.
    # 5. Use comments to explain what the nodes and edges represent.

    print("\n=== GRAPH STRUCTURE ===")
    # Scenario: a "Pal team-up" network for my Palworld server, built like
    # the streaming prompt's viewer network.
    #   Nodes = Pals (the same Pals as Units 3-7).
    #   Edges = players on the server often put those two Pals on the same
    #           team. The edges are undirected: if Lamball teams up with
    #           Cattiva, Cattiva teams up with Lamball.
    # A "you might also like" feature can recommend Pals that are close to
    # the ones a player already uses.
    team_ups = {}
    for a, b in [
        ("Lamball", "Cattiva"), ("Lamball", "Chikipi"), ("Lamball", "Foxparks"),
        ("Cattiva", "Depresso"), ("Chikipi", "Pengullet"),
        ("Foxparks", "Chillet"), ("Foxparks", "Depresso"),
        ("Depresso", "Mossanda"), ("Pengullet", "Chillet"),
        ("Chillet", "Grizzbolt"), ("Mossanda", "Grizzbolt"),
        ("Grizzbolt", "Jetragon"),
    ]:
        add_edge(team_ups, a, b)
    print(f"Pal team-up network: {len(team_ups)} Pals, "
          f"{sum(len(n) for n in team_ups.values()) // 2} undirected edges")
    display_graph(team_ups)

    # ===============================
    # TODO (Student): BFS TRAVERSAL
    # ===============================
    #
    # Requirements:
    # 1. Select a starting node.
    # 2. Perform BFS traversal.
    # 3. Display the traversal order.
    # 4. Use comments to explain how BFS visits nodes level by level.
    # 5. Add at least one additional node or edge
    #    and demonstrate the updated traversal.

    print("\n=== BFS TRAVERSAL ===")
    # Start from Lamball (a new player's first Pal). BFS first visits
    # Lamball's direct team-ups (level 1), then the Pals those connect to
    # (level 2), and so on. A Pal is only visited once even when it can be
    # reached two ways (Depresso is a neighbor of both Cattiva and Foxparks).
    order = bfs(team_ups, "Lamball")
    print("BFS from Lamball:", " -> ".join(order))
    print("Grouped by distance from Lamball:")
    print_levels(team_ups, "Lamball")
    print("Level 1 is the 'close connections' list (like movies a user's direct")
    print("friends watched). Jetragon is 4 hops away, so it would rank last.")

    # Add a new Pal and a new edge, then traverse again.
    print("\nAdding Anubis (new catch) with an edge to Lamball, and an edge Chikipi-Jetragon:")
    add_edge(team_ups, "Anubis", "Lamball")
    add_edge(team_ups, "Chikipi", "Jetragon")
    order = bfs(team_ups, "Lamball")
    print("BFS from Lamball:", " -> ".join(order))
    print_levels(team_ups, "Lamball")
    print("Anubis joined level 1. The Chikipi-Jetragon shortcut moved Jetragon from")
    print("level 4 to level 2, so it would now be recommended much sooner.")

    # Student addition: DFS on the same graph for comparison.
    print("\nDFS from Lamball (for comparison):", " -> ".join(dfs(team_ups, "Lamball")))
    print("DFS followed Cattiva -> Depresso -> Foxparks -> Chillet ... down one chain")
    print("before backing up, so Chikipi (a direct neighbor) came near the end.")

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Start from a different node
    # - Use a disconnected graph
    # - Handle a missing start node safely
    # - Graph containing only one node
    # - Empty graph
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    # 1. Different start node: same nodes, different order.
    print("1. Start from Jetragon instead:", " -> ".join(bfs(team_ups, "Jetragon")))
    print("   Every Pal was still visited once; only the order (distance from the")
    print("   new start) changed.")

    # 2. Missing start node: bfs() checks first and returns [] (no KeyError).
    print("2. Start from 'Lambal' (typo, not in graph):", bfs(team_ups, "Lambal"))

    # 3. Empty graph.
    print("3. Empty graph:", bfs({}, "Lamball"))

    # 4. Graph with one node and no edges.
    print("4. One node, no edges:", bfs({"Jetragon": []}, "Jetragon"))

    # 5. Disconnected graph: two islands with no edge between them.
    islands = {}
    for a, b in [("Lamball", "Cattiva"), ("Cattiva", "Chikipi"),
                 ("Grizzbolt", "Jetragon")]:
        add_edge(islands, a, b)
    reached = bfs(islands, "Lamball")
    missed = [n for n in islands if n not in reached]
    print("5. Disconnected graph, start Lamball:", reached)
    print("   Never reached:", missed, "- BFS only finds the start's connected piece.")
    print("   Shortest path Lamball -> Jetragon:", bfs_shortest_path(islands, "Lamball", "Jetragon"))

    # 6. Cycle and self-loop: the visited set stops infinite looping.
    cyclic = {"A": ["B", "A"], "B": ["C"], "C": ["A"]}
    print("6. Cycle A->B->C->A plus self-loop A->A:", bfs(cyclic, "A"))

    # 7. Dangling edge: a neighbor listed but never added as a key.
    dangling = {"Lamball": ["Cattiva", "Mystery Egg"], "Cattiva": ["Lamball"]}
    print("7. Neighbor 'Mystery Egg' has no entry of its own:", bfs(dangling, "Lamball"))
    print("   graph.get(node, []) treated it as a node with no neighbors instead of")
    print("   raising KeyError.")

    # 8. Directed (one-way) edge: reachable one way only.
    one_way = {}
    add_edge(one_way, "Base", "Cliff Drop", directed=True)
    print("8. One-way edge Base -> Cliff Drop. From Base:", bfs(one_way, "Base"),
          "From Cliff Drop:", bfs(one_way, "Cliff Drop"))

    # ===============================
    # Student addition: REAL-WORLD EXAMPLE
    # ===============================
    print("\n=== REAL-WORLD EXAMPLE: FEWEST-STOP ROUTE BETWEEN MY BASES ===")
    # Nodes = my base and the camps and resource spots on my server.
    # Edges = a direct path my Pals can carry supplies along. The paths are
    # unweighted, so "shortest" means fewest stops, which is exactly what
    # BFS finds. This is the same idea as a GPS or network router finding
    # the route with the fewest hops.
    routes = {}
    for a, b in [
        ("Home Base", "Lumber Camp"), ("Home Base", "Wheat Farm"),
        ("Home Base", "Stone Quarry"), ("Lumber Camp", "River Crossing"),
        ("Wheat Farm", "River Crossing"), ("Stone Quarry", "Ore Ridge"),
        ("River Crossing", "Ore Ridge"), ("River Crossing", "Snow Pass"),
        ("Ore Ridge", "Coal Mine"), ("Snow Pass", "Volcano Outpost"),
        ("Coal Mine", "Volcano Outpost"),
    ]:
        add_edge(routes, a, b)
    display_graph(routes)

    bfs_route = bfs_shortest_path(routes, "Home Base", "Volcano Outpost")
    dfs_route = dfs_path(routes, "Home Base", "Volcano Outpost")
    print(f"\nBFS route ({len(bfs_route) - 1} stops):", " -> ".join(bfs_route))
    print(f"DFS route ({len(dfs_route) - 1} stops):", " -> ".join(dfs_route))
    print("BFS always returns a fewest-stop route in an unweighted graph. DFS returned")
    print("the first route it stumbled into, which here was longer.")

    # ===============================
    # Student addition: BFS BEHAVIOR / PERFORMANCE
    # ===============================
    print("\n=== BFS BEHAVIOR: O(V + E) ===")
    # Grid graphs (like a tile map). Each one has about 4x the nodes of the
    # one before it, so an O(V + E) traversal should take about 4x as long.
    print(f"{'Grid':>9} {'V':>7} {'E':>8} {'visited':>8} {'time':>10}")
    for size in (50, 100, 200, 400):
        grid = make_grid(size, size)
        v = len(grid)
        e = sum(len(n) for n in grid.values()) // 2
        t0 = time.perf_counter()
        visited = bfs(grid, (0, 0))
        ms = (time.perf_counter() - t0) * 1000
        print(f"{size}x{size:<5} {v:>7,} {e:>8,} {len(visited):>8,} {ms:>7.2f} ms")
    print("Every node was visited exactly once. Each 4x step in size took roughly 4-6x")
    print("as long, close to the linear O(V + E) growth BFS should have.")

    print("\n=== WHY THE QUEUE TYPE MATTERS ===")
    # A star graph puts every leaf in the queue at once. That is the worst
    # case for list.pop(0), which shifts every remaining item on each call.
    print(f"{'Leaves':>7} {'deque':>10} {'list.pop(0)':>13}")
    for n in (10_000, 20_000, 40_000):
        star = make_star(n)
        t0 = time.perf_counter()
        bfs(star, "hub")
        t_deque = (time.perf_counter() - t0) * 1000
        t0 = time.perf_counter()
        bfs_list_queue(star, "hub")
        t_list = (time.perf_counter() - t0) * 1000
        print(f"{n:>7,} {t_deque:>7.2f} ms {t_list:>10.2f} ms")
    print("Doubling the leaves about doubled the deque time (O(1) per dequeue) but")
    print("about quadrupled the list time (O(n) per dequeue, O(n^2) overall). The")
    print("difference only shows up when many nodes wait in the queue at once.")


if __name__ == "__main__":
    main()
