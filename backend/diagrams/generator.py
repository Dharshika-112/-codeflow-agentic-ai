import ast

# Color mapping per node type
NODE_COLORS = {
    "start":      "#4CAF50",  # green
    "end":        "#F44336",  # red
    "function":   "#2196F3",  # blue
    "class":      "#9C27B0",  # purple
    "loop":       "#FF9800",  # orange
    "decision":   "#00BCD4",  # cyan
    "assignment": "#607D8B",  # grey-blue
    "return":     "#E91E63",  # pink
    "call":       "#795548",  # brown
    "merge":      "#9E9E9E",  # grey
    "exit_loop":  "#FF5722",  # deep orange
}

def generate_diagram(code: str) -> dict:
    """Returns structured nodes and edges for D3 visualization."""
    tree = ast.parse(code)
    nodes = []
    edges = []
    counter = [0]

    def uid(prefix="N"):
        counter[0] += 1
        return f"{prefix}{counter[0]}"

    def add_node(nid, label, node_type):
        nodes.append({
            "id": nid,
            "label": label[:50],
            "type": node_type,
            "color": NODE_COLORS.get(node_type, "#607D8B"),
            "step": len(nodes) + 1
        })

    def add_edge(src, dst, label=""):
        edges.append({"from": src, "to": dst, "label": label})

    def safe(text):
        return str(text).replace('"', "'")[:50]

    def process_body(body, parent_id):
        prev = parent_id
        for node in body:
            prev = process_node(node, prev)
        return prev

    def process_node(node, parent_id):
        if isinstance(node, ast.FunctionDef):
            nid = uid("F")
            add_node(nid, f"def {node.name}()", "function")
            add_edge(parent_id, nid)
            end = process_body(node.body, nid)
            return end

        elif isinstance(node, ast.ClassDef):
            nid = uid("C")
            add_node(nid, f"class {node.name}", "class")
            add_edge(parent_id, nid)
            end = process_body(node.body, nid)
            return end

        elif isinstance(node, ast.For):
            nid = uid("L")
            label = f"for {safe(ast.unparse(node.target))} in {safe(ast.unparse(node.iter))}"
            add_node(nid, label, "loop")
            add_edge(parent_id, nid)
            body_end = process_body(node.body, nid)
            add_edge(body_end, nid, "repeat")
            exit_id = uid("E")
            add_node(exit_id, "exit loop", "exit_loop")
            add_edge(nid, exit_id, "done")
            return exit_id

        elif isinstance(node, ast.While):
            nid = uid("W")
            add_node(nid, f"while {safe(ast.unparse(node.test))}", "decision")
            add_edge(parent_id, nid)
            body_end = process_body(node.body, nid)
            add_edge(body_end, nid, "repeat")
            exit_id = uid("E")
            add_node(exit_id, "exit loop", "exit_loop")
            add_edge(nid, exit_id, "false")
            return exit_id

        elif isinstance(node, ast.If):
            nid = uid("D")
            add_node(nid, f"if {safe(ast.unparse(node.test))}", "decision")
            add_edge(parent_id, nid)
            merge_id = uid("M")
            add_node(merge_id, "merge", "merge")
            true_end = process_body(node.body, nid)
            add_edge(true_end, merge_id, "")
            if node.orelse:
                false_end = process_body(node.orelse, nid)
                add_edge(false_end, merge_id, "")
            else:
                add_edge(nid, merge_id, "false")
            return merge_id

        elif isinstance(node, ast.Return):
            nid = uid("R")
            val = safe(ast.unparse(node.value)) if node.value else "None"
            add_node(nid, f"return {val}", "return")
            add_edge(parent_id, nid)
            return nid

        elif isinstance(node, ast.Assign):
            nid = uid("A")
            add_node(nid, safe(ast.unparse(node)), "assignment")
            add_edge(parent_id, nid)
            return nid

        elif isinstance(node, ast.Expr) and isinstance(node.value, ast.Call):
            nid = uid("X")
            add_node(nid, safe(ast.unparse(node.value)), "call")
            add_edge(parent_id, nid)
            return nid

        return parent_id

    start_id = "START"
    end_id = "END"
    add_node(start_id, "Start", "start")
    last = process_body(tree.body, start_id)
    add_node(end_id, "End", "end")
    add_edge(last, end_id)

    return {"nodes": nodes, "edges": edges}
