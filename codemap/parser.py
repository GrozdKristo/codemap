import os
import ast

def parse_repo(path):
    tree = {}

    for root, _, files in os.walk(path):
        for file in files:
            if file.endswith(".py"):
                filepath = os.path.join(root, file)
                with open(filepath, "r", encoding="utf-8") as f:
                    try:
                        source = f.read()
                        parsed = ast.parse(source)
                        rel_path = os.path.relpath(filepath, path)
                        tree[rel_path] = extract_defs(parsed)
                    except Exception:
                        continue
    return tree

def extract_defs(node):
    defs = []
    for n in ast.walk(node):
        if isinstance(n, ast.FunctionDef):
            defs.append(f"func:{n.name}")
        elif isinstance(n, ast.ClassDef):
            defs.append(f"class:{n.name}")
    return defs
