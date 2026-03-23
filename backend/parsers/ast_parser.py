import ast

def parse_code(tree):
    functions = []
    loops = []
    variables = []
    classes = []
    has_recursion = False
    max_loop_depth = [0]

    def walk_depth(node, loop_depth=0):
        if isinstance(node, ast.ClassDef):
            classes.append(node.name)

        if isinstance(node, ast.FunctionDef):
            functions.append(node.name)
            # Check recursion: function calls itself
            for child in ast.walk(node):
                if isinstance(child, ast.Call):
                    if isinstance(child.func, ast.Name) and child.func.id == node.name:
                        nonlocal has_recursion
                        has_recursion = True

        if isinstance(node, (ast.For, ast.While)):
            current_depth = loop_depth + 1
            max_loop_depth[0] = max(max_loop_depth[0], current_depth)
            if isinstance(node, ast.For):
                loops.append(f"for {ast.unparse(node.target)} in {ast.unparse(node.iter)}")
            else:
                loops.append(f"while {ast.unparse(node.test)}")
            for child in ast.iter_child_nodes(node):
                walk_depth(child, current_depth)
            return

        if isinstance(node, ast.Assign):
            for target in node.targets:
                if isinstance(target, ast.Name):
                    variables.append(f"{target.id} = {ast.unparse(node.value)}")

        for child in ast.iter_child_nodes(node):
            walk_depth(child, loop_depth)

    walk_depth(tree)

    return {
        "functions": functions,
        "loops": loops,
        "variables": variables,
        "classes": classes,
        "has_recursion": has_recursion,
        "nested_loop_depth": max_loop_depth[0]
    }
