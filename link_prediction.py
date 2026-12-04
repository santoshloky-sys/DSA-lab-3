from itertools import combinations

DATA_FILE = "contact-high-school-proj-graph.txt"
NUMBER_OF_NODES = 327
BETA = 0.1
MAX_PATH_LENGTH = 6


def read_graph(filename):
    """Read the file and build an undirected adjacency list."""
    graph = {node: set() for node in range(1, NUMBER_OF_NODES + 1)}

    with open(filename, "r", encoding="utf-8") as file:
        for line in file:
            parts = line.split()

            # Skip empty lines.
            if not parts:
                continue

            # Each data line contains: node1 node2 weight.
            u = int(parts[0])
            v = int(parts[1])

            # Ignore self-edges, as specified in the project.
            if u == v:
                continue

            # An undirected edge must be stored in both directions.
            graph[u].add(v)
            graph[v].add(u)

    return graph


def get_missing_edges(graph):
    """Return all pairs of nodes that do not already have an edge."""
    missing_edges = []

    for u, v in combinations(sorted(graph.keys()), 2):
        if v not in graph[u]:
            missing_edges.append((u, v))

    return missing_edges


def jaccard_score(graph, u, v):
    """JC = common neighbors / total distinct neighbors."""
    neighbors_u = graph[u]
    neighbors_v = graph[v]

    common = neighbors_u & neighbors_v
    union = neighbors_u | neighbors_v

    if not union:
        return 0.0

    return len(common) / len(union)


def calculate_jaccard(graph, missing_edges):
    """Calculate and sort Jaccard scores for every missing edge."""
    scores = []

    for u, v in missing_edges:
        score = jaccard_score(graph, u, v)
        scores.append((u, v, score))

    # Highest score first. Node IDs provide stable tie-breaking.
    scores.sort(key=lambda item: (-item[2], item[0], item[1]))
    return scores


def calculate_katz(graph, missing_edges):
    """
    Calculate Katz scores for path lengths 2 through 6.

    Dynamic programming counts the number of walks of each exact length:
    paths_count[u][v] is the number of walks from u to v of that length.

    For length 1, the adjacency list gives the count.
    Each next length is calculated by extending every previous walk
    by one edge.
    """
    nodes = sorted(graph.keys())

    # Store a score for every missing edge.
    scores = {(u, v): 0.0 for u, v in missing_edges}

    # Number of walks of length 1 from each node to its neighbors.
    previous = {
        u: {v: 1 for v in graph[u]}
        for u in nodes
    }

    # Compute walk counts for lengths 2, 3, 4, 5, and 6.
    for length in range(2, MAX_PATH_LENGTH + 1):
        current = {u: {} for u in nodes}

        for start in nodes:
            # Extend each walk ending at 'middle' by one edge.
            for middle, count in previous[start].items():
                for destination in graph[middle]:
                    current[start][destination] = (
                        current[start].get(destination, 0) + count
                    )

        beta_power = BETA ** length

        # Add beta^length * number of walks to each missing edge.
        for u, v in missing_edges:
            number_of_walks = current[u].get(v, 0)
            scores[(u, v)] += beta_power * number_of_walks

        previous = current

    result = [(u, v, score) for (u, v), score in scores.items()]
    result.sort(key=lambda item: (-item[2], item[0], item[1]))
    return result


def write_top_k(filename, ranked_edges, k, algorithm_name):
    """Write the top K ranked missing edges into a text file."""
    with open(filename, "w", encoding="utf-8") as file:
        file.write(f"Top {k} nonexistent edges by {algorithm_name}\\n")
        file.write("Node1 Node2 Score\\n")

        for u, v, score in ranked_edges[:k]:
            file.write(f"{u} {v} {score:.10f}\\n")


def main():
    graph = read_graph(DATA_FILE)

    # Number of edges in an undirected graph is counted once per pair.
    edge_count = sum(len(neighbors) for neighbors in graph.values()) // 2
    print("Number of nodes:", len(graph))
    print("Number of edges:", edge_count)

    missing_edges = get_missing_edges(graph)
    print("Number of nonexistent edges:", len(missing_edges))

    k = int(input("Enter K (number of top edges): "))

    if k < 1:
        print("K must be greater than 0.")
        return

    if k > len(missing_edges):
        print("K is larger than the number of nonexistent edges.")
        k = len(missing_edges)

    print("Calculating Jaccard scores...")
    jaccard_ranked = calculate_jaccard(graph, missing_edges)
    write_top_k("Jaccard.txt", jaccard_ranked, k, "Jaccard Coefficient")

    print("Calculating Katz scores...")
    katz_ranked = calculate_katz(graph, missing_edges)
    write_top_k("Katz.txt", katz_ranked, k, "Katz Score")

    print("Finished. Jaccard.txt and Katz.txt have been created.")


if __name__ == "__main__":
    main()
