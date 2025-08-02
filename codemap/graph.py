import graphviz

def generate_graph(tree, out_file):
    dot = graphviz.Digraph(comment="Code Structure Map")
    for file, defs in tree.items():
        dot.node(file, shape="box", style="filled", fillcolor="#f0f0f0")
        for d in defs:
            dot.node(f"{file}:{d}", label=d)
            dot.edge(file, f"{file}:{d}")
    dot.render(out_file, format="svg", cleanup=True)
