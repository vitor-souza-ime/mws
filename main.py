import networkx as nx
import matplotlib.pyplot as plt

# -----------------------------
# Parâmetros do modelo
# -----------------------------
n = 30      # número de nós
k = 4       # cada nó conectado aos k vizinhos mais próximos
p = 0.2     # probabilidade de reconexão (rewiring)

# -----------------------------
# Geração do grafo
# -----------------------------
G = nx.watts_strogatz_graph(n, k, p)

# -----------------------------
# Métricas da rede
# -----------------------------
num_nodes = G.number_of_nodes()
num_edges = G.number_of_edges()

clustering = nx.average_clustering(G)
avg_path = nx.average_shortest_path_length(G)

degree_sequence = sorted([d for n, d in G.degree()], reverse=True)

# -----------------------------
# Saída na CLI
# -----------------------------
print("=== ANÁLISE DA REDE WATTS-STROGATZ ===")
print(f"Número de nós: {num_nodes}")
print(f"Número de arestas: {num_edges}")
print(f"Grau médio: {sum(degree_sequence)/num_nodes:.2f}")
print(f"Coeficiente médio de clusterização: {clustering:.4f}")
print(f"Comprimento médio do caminho: {avg_path:.4f}")

print("\nDistribuição de graus:")
for node, degree in G.degree():
    print(f"Nó {node}: grau {degree}")
#print(degree_sequence)

# -----------------------------
# Visualização do grafo
# -----------------------------
pos = nx.spring_layout(G, seed=42)

plt.figure(figsize=(8,6))
nx.draw(G, pos,
        node_color="lightblue",
        edge_color="gray",
        node_size=500,
        with_labels=True)

plt.title("Rede Watts-Strogatz (Small-World)")
plt.show()
