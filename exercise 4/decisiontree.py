from collections import defaultdict

# ---------- HELPER FUNCTIONS ----------
def calculate_entropy(dataset, target_index):
    counts = defaultdict(int)
    for row in dataset:
        counts[row[target_index]] += 1

    total = len(dataset)
    entropy = 0
    for c in counts.values():
        if c != 0:
            p = c / total
            entropy -= p * math.log2(p)
    return entropy


def best_attribute(dataset, headers, target_index, attributes):
    base_entropy = calculate_entropy(dataset, target_index)
    best_gain = -1
    best_attr = None

    for attr in attributes:
        col = headers.index(attr)
        subsets = defaultdict(list)

        for row in dataset:
            subsets[row[col]].append(row)

        weighted_entropy = 0
        for subset in subsets.values():
            weight = len(subset) / len(dataset)
            weighted_entropy += weight * calculate_entropy(subset, target_index)

        gain = base_entropy - weighted_entropy

        if gain > best_gain:
            best_gain = gain
            best_attr = attr

    return best_attr


def build_tree(dataset, headers, target_index, attributes):
    target_values = [row[target_index] for row in dataset]

    # If all targets same → leaf
    if len(set(target_values)) == 1:
        return target_values[0]

    # If no attributes left → majority class
    if not attributes:
        return max(set(target_values), key=target_values.count)

    root = best_attribute(dataset, headers, target_index, attributes)
    tree = {root: {}}

    col = headers.index(root)
    values = set(row[col] for row in dataset)

    for val in values:
        subset = [row for row in dataset if row[col] == val]

        if not subset:
            tree[root][val] = max(set(target_values), key=target_values.count)
        else:
            remaining = [a for a in attributes if a != root]
            tree[root][val] = build_tree(subset, headers, target_index, remaining)

    return tree


# ---------- NOTEBOOK STYLE TREE PRINTER ----------
def print_notebook_tree(tree):
    root = list(tree.keys())[0]
    branches = tree[root]

    print("\n")
    print(" " * 20 + root)
    print(" " * 10 + "/" + " " * 8 + "|" + " " * 8 + "\\")

    branch_names = list(branches.keys())
    branch_names.sort()

    print(" " * 7 + f"{branch_names[0]}" + " " * 8 +
          f"{branch_names[1]}" + " " * 8 +
          f"{branch_names[2]}")

    print(" " * 7 + "|" + " " * 18 + "|" + " " * 18 + "|")

    # Sunny branch
    sunny = branches[branch_names[0]]
    overcast = branches[branch_names[1]]
    rain = branches[branch_names[2]]

    sunny_attr = list(sunny.keys())[0]
    rain_attr = list(rain.keys())[0]

    print(" " * 5 + sunny_attr + " " * 25 +
          overcast + " " * 12 +
          rain_attr)

    print(" " * 4 + "/     \\" + " " * 24 + "/     \\")

    sunny_vals = list(sunny[sunny_attr].keys())
    rain_vals = list(rain[rain_attr].keys())

    print(" " * 3 + f"{sunny_vals[0]}" + "   " + f"{sunny_vals[1]}" +
          " " * 23 +
          f"{rain_vals[0]}" + "   " + f"{rain_vals[1]}")

    print(" " * 4 + "|       |" + " " * 24 + "|       |")

    print(" " * 4 + sunny[sunny_attr][sunny_vals[0]] +
          "       " +
          sunny[sunny_attr][sunny_vals[1]] +
          " " * 24 +
          rain[rain_attr][rain_vals[0]] +
          "       " +
          rain[rain_attr][rain_vals[1]])


# ---------- MAIN PROGRAM ----------
filename = input("Enter dataset file name: ")

try:
    with open(filename) as f:
        lines = [line.strip().split() for line in f if line.strip()]
except FileNotFoundError:
    print("File not found!")
    exit()

headers = lines[0]
data = lines[1:]
target_index = 0

attributes = headers[1:]

# Build Decision Tree
decision_tree = build_tree(data, headers, target_index, attributes)

print("\n" + "="*60)
print(f"{'FINAL DECISION TREE':^60}")
print("="*60)

print_notebook_tree(decision_tree)