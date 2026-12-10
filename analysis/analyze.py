import ast
from pathlib import Path


SOURCE = Path(__file__).parent.parent / "spaceinvaders.py"
OUTPUT = Path(__file__).parent


def line_count(node):
    if hasattr(node, "end_lineno") and node.end_lineno:
        return node.end_lineno - node.lineno + 1

    return 1


def get_classes(tree):
    return {
        node.name: node
        for node in tree.body
        if isinstance(node, ast.ClassDef)
    }


def get_methods(class_node):
    return [
        node
        for node in class_node.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    ]


def find_class_references(node, class_names):
    references = set()

    for child in ast.walk(node):
        if isinstance(child, ast.Name):
            if child.id in class_names:
                references.add(child.id)

    return references


def generate_classes_dot(classes):
    class_names = set(classes.keys())

    lines = [
        "digraph SpaceInvadersClasses {",
        '    graph [rankdir=LR, fontname="Arial"];',
        '    node [shape=box, style="rounded", fontname="Arial"];',
        '    edge [fontname="Arial"];',
        "",
    ]

    # N??s das classes
    for name, class_node in classes.items():
        methods = get_methods(class_node)
        loc = line_count(class_node)

        label = (
            f"{name}\\n"
            f"LOC: {loc}\\n"
            f"M??todos: {len(methods)}"
        )

        lines.append(
            f'    "{name}" [label="{label}"];'
        )

    lines.append("")

    # Rela????es entre classes
    for name, class_node in classes.items():
        references = find_class_references(class_node, class_names)

        for reference in sorted(references):
            if reference != name:
                lines.append(
                    f'    "{name}" -> "{reference}" [label="usa"];'
                )

    lines.append("}")

    output = OUTPUT / "classes.dot"
    output.write_text("\n".join(lines), encoding="utf-8")

    return output


def generate_methods_dot(classes):
    lines = [
        "digraph SpaceInvadersMethods {",
        '    graph [rankdir=LR, fontname="Arial"];',
        '    node [shape=box, fontname="Arial"];',
        '    edge [fontname="Arial"];',
        "",
    ]

    # Ordena m??todos pelo tamanho, do maior para o menor
    methods = []

    for class_name, class_node in classes.items():
        for method in get_methods(class_node):
            methods.append({
                "class": class_name,
                "name": method.name,
                "loc": line_count(method),
                "line": method.lineno,
            })

    methods.sort(key=lambda item: item["loc"], reverse=True)

    for index, method in enumerate(methods):
        node_id = f"method_{index}"

        label = (
            f'{method["class"]}::{method["name"]}\\n'
            f'LOC: {method["loc"]}\\n'
            f'linha inicial: {method["line"]}'
        )

        lines.append(
            f'    "{node_id}" [label="{label}"];'
        )

    lines.append("")

    # Liga cada m??todo ao pr??ximo, mantendo a ordem de tamanho.
    # Isso cria uma visualiza????o clara de ranking.
    for index in range(len(methods) - 1):
        current = f"method_{index}"
        next_node = f"method_{index + 1}"

        lines.append(
            f'    "{current}" -> "{next_node}" '
            '[style=invis];'
        )

    lines.append("}")

    output = OUTPUT / "methods.dot"
    output.write_text("\n".join(lines), encoding="utf-8")

    return output


def print_report(classes):
    print("\n=== AN??LISE DO SPACE INVADERS ===\n")

    for class_name, class_node in classes.items():
        methods = get_methods(class_node)

        print(
            f"{class_name}: "
            f"{line_count(class_node)} linhas, "
            f"{len(methods)} m??todos"
        )

        for method in sorted(
            methods,
            key=lambda m: line_count(m),
            reverse=True
        ):
            print(
                f"    {method.name}: "
                f"{line_count(method)} linhas"
            )

        print()


def main():
    source = SOURCE.read_text(encoding="utf-8")
    tree = ast.parse(source)

    classes = get_classes(tree)

    classes_dot = generate_classes_dot(classes)
    methods_dot = generate_methods_dot(classes)

    print_report(classes)

    print("Arquivos gerados:")
    print(f"  {classes_dot}")
    print(f"  {methods_dot}")


if __name__ == "__main__":
    main()