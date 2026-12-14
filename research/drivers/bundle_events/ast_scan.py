import ast, sys, pathlib
root = pathlib.Path(sys.argv[1])
files = list((root/"intraday").glob("*.py")) + list((root/"intraday/alphas").glob("*.py")) + list((root/"alphas/ix").glob("*.py"))
def is_array_index(e):
    # element that could be an index array: Name, Attribute, Subscript, Call (not Slice, not Constant)
    return isinstance(e, (ast.Name, ast.Subscript, ast.Call, ast.Attribute, ast.BinOp))
for f in files:
    src = f.read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        tgts = []
        if isinstance(node, ast.Assign): tgts = node.targets
        elif isinstance(node, ast.AugAssign): tgts = [node.target]
        for t in tgts:
            if not isinstance(t, ast.Subscript): continue
            sl = t.slice
            elts = sl.elts if isinstance(sl, ast.Tuple) else [sl]
            n_idx = sum(is_array_index(e) for e in elts)
            if isinstance(sl, ast.Tuple) and n_idx >= 2 or (isinstance(sl, ast.Tuple) and n_idx>=1 and any(isinstance(e, ast.Subscript) for e in elts)):
                print(f"{f.relative_to(root)}:{node.lineno}: {ast.get_source_segment(src, node)[:110]}")
