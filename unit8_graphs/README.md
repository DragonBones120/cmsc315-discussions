# Unit 8 Discussion: Breadth-First Search (BFS)

## Overview

This assignment explores graph traversal using Breadth-First Search (BFS).

## Learning Objectives

- Represent graphs using adjacency lists
- Implement BFS
- Use queues in graph traversal
- Analyze graph traversal behavior

## Requirements

1. Create a graph.
2. Perform BFS traversal.
3. Add nodes or edges.
4. Demonstrate edge cases.
5. Analyze BFS behavior.
6. Create a real-world graph example.


## Implementation

### Scenario

I kept the Palworld theme from Units 3–7. The main graph was a "Pal team-up" network for my server. Each node was a Pal, and an undirected edge meant that players often put those two Pals on the same team. It worked like the streaming prompt's viewer network: BFS from the Pal a player already used found the closest "you might also like" Pals first. The real-world example was a route map between my base and the camps and resource spots on my server, where BFS found the route with the fewest stops.

### How to Run

From the repository root:

```
python unit8_graphs/unit8_discussion.py
```

### Design

| Function | What it did |
|---|---|
| `bfs` | Returned `[]` if the start node was missing. Otherwise it put the start in a `deque`, marked it visited, and repeatedly took the front node, recorded it, and queued every unvisited neighbor. Nodes were marked visited when they were queued, so none could be queued twice. |
| `add_edge` | Added an edge to the adjacency list (both directions unless `directed=True`) and created missing nodes. |
| `display_graph` | Printed each node and its neighbors on one line. |
| `bfs_levels` | Ran BFS while recording each node's distance (number of edges) from the start, so the output could show the traversal level by level. |
| `bfs_shortest_path` | Ran BFS while recording which node discovered each node (its parent), then walked the parents back from the goal to build a fewest-edge path. Returned `None` if the goal could not be reached. |
| `dfs` / `dfs_path` | Iterative depth-first search with a list used as a stack, added for comparison. Neighbors were pushed in reverse so they were explored in listed order. |
| `bfs_list_queue` | The same BFS with a plain list and `pop(0)` as the queue, used only to time against the `deque` version. |
| `make_grid` / `make_star` | Built large test graphs for the performance section. |

- **Why a queue:** first in, first out meant every node at distance 1 came out before any node at distance 2, which is what made BFS level by level.
- **Why a visited set:** the graphs had cycles (for example Lamball–Cattiva–Depresso–Foxparks–Lamball). The set stopped BFS from revisiting nodes and made each check O(1).
- **Dangling edges:** neighbors were read with `graph.get(node, [])`, so a neighbor that was listed but never added as a key did not raise `KeyError`.

### Results

The team-up network started with 10 Pals and 12 edges. BFS from Lamball:

| Level | Pals |
|---|---|
| 0 | Lamball |
| 1 | Cattiva, Chikipi, Foxparks |
| 2 | Depresso, Pengullet, Chillet |
| 3 | Mossanda, Grizzbolt |
| 4 | Jetragon |

Then I added a new node (Anubis, linked to Lamball) and a new edge (Chikipi–Jetragon). Anubis joined level 1, and the shortcut moved Jetragon from level 4 to level 2. DFS from Lamball on the updated graph went Lamball → Cattiva → Depresso → Foxparks → Chillet → Pengullet → Chikipi → … because it followed one chain as far as it could before backing up, so Chikipi (a direct neighbor) was visited seventh.

Real-world route map (9 locations, 11 paths), Home Base to Volcano Outpost:

| Search | Route | Stops |
|---|---|---|
| BFS | Home Base → Lumber Camp → River Crossing → Snow Pass → Volcano Outpost | 4 |
| DFS | Home Base → Lumber Camp → River Crossing → Ore Ridge → Coal Mine → Volcano Outpost | 5 |

### Edge Cases Tested

| Test | Result |
|---|---|
| Different start node | Starting at Jetragon still visited all 11 Pals once; only the order changed. |
| Missing start node (`"Lambal"` typo) | Returned `[]` instead of raising `KeyError`. |
| Empty graph | Returned `[]`. |
| One node, no edges | Returned `['Jetragon']`. |
| Disconnected graph | From Lamball, BFS reached only Lamball, Cattiva, and Chikipi. Grizzbolt and Jetragon were on a separate island, and `bfs_shortest_path` returned `None`. |
| Cycle plus self-loop | A→B→C→A with A→A visited `['A', 'B', 'C']` and stopped. |
| Dangling edge | `"Mystery Egg"` was listed as a neighbor but had no key. It was visited as a node with no neighbors. |
| One-way (directed) edge | Base → Cliff Drop: BFS from Base reached both, but BFS from Cliff Drop reached only itself. |

### Performance

Grid graphs (BFS from a corner, one run):

| Grid | V | E | Visited | Time |
|---|---|---|---|---|
| 50×50 | 2,500 | 4,900 | 2,500 | 0.48 ms |
| 100×100 | 10,000 | 19,800 | 10,000 | 2.29 ms |
| 200×200 | 40,000 | 79,600 | 40,000 | 13.46 ms |
| 400×400 | 160,000 | 319,200 | 160,000 | 70.11 ms |

Each step had 4 times the nodes and took about 4–6 times as long, close to the linear O(V + E) growth BFS should have.

Queue type (star graph: one hub linked to every leaf, so all leaves waited in the queue at once):

| Leaves | `deque` | `list.pop(0)` |
|---|---|---|
| 10,000 | 1.25 ms | 78.15 ms |
| 20,000 | 2.98 ms | 313.01 ms |
| 40,000 | 5.25 ms | 1,251.10 ms |

Times were from one run and varied a little between runs.

### Observations

- BFS explored in rings around the start, so it naturally answered "what is closest?" questions: the nearest recommendations, the fewest-hop route, or friends-of-friends in a social network.
- In an unweighted graph, the first time BFS reached a node was along a shortest path, so recording parents was enough to rebuild that path. DFS gave no such guarantee, and on my route map it returned a longer route.
- DFS dove down one branch first. That suited problems that needed to explore a whole path, such as checking whether any route existed, detecting cycles, or following a chain of similar content to a niche recommendation.
- Memory differed: BFS had to hold a whole level in its queue, which could be very wide in a social graph, while DFS held only the current path (plus unexplored siblings) on its stack.
- The queue data structure mattered. `list.pop(0)` shifted every remaining item, so doubling the queue size made that version about 4 times slower (O(n²) overall), while `deque.popleft()` stayed O(1).

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare BFS and DFS conceptually and describe real-world applications and use cases.

