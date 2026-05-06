from graphviz import Digraph


def build_graph(node, graph=None, parent_id=None, counter=[0]):
    """
    Recursively build a Graphviz graph from the parse tree
    """

    if graph is None:
        graph = Digraph(format="png")
        graph.attr(rankdir="TB")  # Top to Bottom

    # Unique ID for each node
    node_id = str(counter[0])
    counter[0] += 1

    # Add current node
    graph.node(node_id, label=node.symbol)

    # Connect to parent
    if parent_id is not None:
        graph.edge(parent_id, node_id)

    # Recurse for children
    for child in node.children:
        build_graph(child, graph, node_id, counter)

    return graph


def generate_tree(root):
    """
    Wrapper function to generate full parse tree
    """
    return build_graph(root)