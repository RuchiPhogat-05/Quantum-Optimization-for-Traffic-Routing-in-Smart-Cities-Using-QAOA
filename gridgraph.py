from graphs import random


def create_weighted_grid_graph(n_rows, n_cols):
    """Creates a 2D grid graph (n_rows x n_cols) and assigns random weights."""
    G_grid = nx.grid_2d_graph(n_rows, n_cols)
    
    # 1. Generate random weights (e.g., between 1 and 10) for congestion
    weights = {
        (u, v): random.randint(1, 10) 
        for u, v in G_grid.edges()
    }
    
    # 2. Apply the weights to the graph
    nx.set_edge_attributes(G_grid, weights, 'weight')
    
    # Map node labels from (i, j) to integers 0, 1, 2... for Qiskit compatibility
    G_grid = nx.convert_node_labels_to_integers(G_grid)
    
    print(f"Grid Graph created with {G_grid.number_of_nodes()} nodes.")
    return G_grid

# Example usage: A 4x4 city block (16 nodes)
Grid_Graph = create_weighted_grid_graph(4, 4)