import csv
import math

# =====================================
# PRINT DATASET DESCRIPTION
# =====================================
def print_dataset_description():
    print("\nWINE DATASET DESCRIPTION")
    print("-" * 35)
    print("Alcohol : Percentage of alcohol present in the wine")
    print("Acidity : Total acidity level affecting wine taste")
    print("Sugar   : Residual sugar content in wine")
    print("pH      : Acidity / alkalinity balance of wine")
    print("Class   : Category / Type of wine (Target Output)")
    print("-" * 35)


# =====================================
# PRINT CLASS DISTRIBUTION
# =====================================
def print_class_distribution(data):
    class_count = {}

    for _, label in data:
        class_count[label] = class_count.get(label, 0) + 1

    print("\nCLASS DISTRIBUTION")
    print("-" * 25)
    for label, count in class_count.items():
        print(f"{label} : {count}")
    print("-" * 25)


# =====================================
# DISTANCE METRIC
# =====================================
def distance_metric(a, b, r):
    total = sum(abs(x - y) ** r for x, y in zip(a, b))
    return total ** (1 / r)


# =====================================
# LOAD DATASET
# =====================================
def load_data(filename):
    data = []
    try:
        with open(filename, 'r') as f:
            reader = csv.reader(f)
            for row in reader:
                features = list(map(float, row[:-1]))
                label = row[-1]
                data.append((features, label))
        return data
    except FileNotFoundError:
        print("Error: data.csv not found.")
        return []


# =====================================
# MIN-MAX NORMALIZATION
# =====================================
def normalize(data):
    feature_count = len(data[0][0])

    mins = [min(row[0][i] for row in data) for i in range(feature_count)]
    maxs = [max(row[0][i] for row in data) for i in range(feature_count)]

    normalized_list = []

    for features, label in data:
        norm_features = []
        for i in range(feature_count):
            if maxs[i] != mins[i]:
                value = (features[i] - mins[i]) / (maxs[i] - mins[i])
            else:
                value = 0.0
            norm_features.append(value)

        normalized_list.append((features, norm_features, label))

    return normalized_list, mins, maxs


# =====================================
# VOTING MECHANISM
# =====================================
def vote(neighbors, voting_type):

    if voting_type == "1":   # Unweighted
        counts = {}
        for _, _, _, label in neighbors:
            counts[label] = counts.get(label, 0) + 1

        print("\n--- Unweighted Voting ---")
        print("Class Frequency:", counts)

        return max(counts, key=counts.get)

    else:   # Weighted
        weighted_scores = {}

        for _, _, dist, label in neighbors:
            weight = 1 / (dist + 1e-9)
            weighted_scores[label] = weighted_scores.get(label, 0) + weight

        print("\n--- Weighted Voting ---")
        print("Weighted Scores:", weighted_scores)

        return max(weighted_scores, key=weighted_scores.get)


# =====================================
# KNN ALGORITHM
# =====================================
def knn(data, query, k, r_value, voting_type):

    distances = []

    for original, normalized, label in data:
        d = distance_metric(normalized, query, r_value)
        distances.append((original, normalized, d, label))

    distances.sort(key=lambda x: x[2])

    # PRINT ALL DISTANCES
    print("\nALL DISTANCES (Sorted)")
    print(f"{'Rank':<5} {'Alcohol':<10} {'Acidity':<10} {'Sugar':<10} {'pH':<10} {'Distance':<10} {'Class'}")
    print("-" * 85)

    for i, (orig, _, d, label) in enumerate(distances, 1):
        print(f"{i:<5} "
              f"{orig[0]:<10} "
              f"{orig[1]:<10} "
              f"{orig[2]:<10} "
              f"{orig[3]:<10} "
              f"{d:<10.4f} "
              f"{label}")

    # TOP K NEIGHBORS
    neighbors = distances[:k]

    print(f"\nTOP {k} NEIGHBORS")
    print(f"{'Rank':<5} {'Alcohol':<10} {'Acidity':<10} {'Sugar':<10} {'pH':<10} {'Distance':<10} {'Class'}")
    print("-" * 85)

    for i, (orig, _, d, label) in enumerate(neighbors, 1):
        print(f"{i:<5} "
              f"{orig[0]:<10} "
              f"{orig[1]:<10} "
              f"{orig[2]:<10} "
              f"{orig[3]:<10} "
              f"{d:<10.4f} "
              f"{label}")

    predicted_class = vote(neighbors, voting_type)

    print("\nFINAL PREDICTED WINE CLASS:", predicted_class)

    return predicted_class


# =====================================
# MAIN FUNCTION
# =====================================
def main():

    print("\nKNN CLASSIFIER – WINE DATASET")

    data = load_data("data.csv")

    if not data:
        return

    print_dataset_description()
    print_class_distribution(data)

    print("\nORIGINAL DATASET")
    print(f"{'Alcohol':<10} {'Acidity':<10} {'Sugar':<10} {'pH':<10} {'Class'}")
    print("-" * 60)

    for features, label in data:
        print(f"{features[0]:<10} {features[1]:<10} {features[2]:<10} {features[3]:<10} {label}")

    print("\nApplying Min-Max Normalization...")
    processed_data, mins, maxs = normalize(data)

    print("\nNORMALIZED DATASET")
    print(f"{'Alcohol':<10} {'Acidity':<10} {'Sugar':<10} {'pH':<10} {'Class'}")
    print("-" * 60)

    for _, norm, label in processed_data:
        print(f"{norm[0]:<10.4f} {norm[1]:<10.4f} {norm[2]:<10.4f} {norm[3]:<10.4f} {label}")

    while True:

        print("\n1. Predict Wine Class")
        print("2. Exit")

        choice = input("Enter choice: ")

        if choice == "2":
            break

        print("\nEnter Wine Details:")

        query = [
            float(input("Alcohol: ")),
            float(input("Acidity: ")),
            float(input("Sugar: ")),
            float(input("pH: "))
        ]

        normalized_query = []

        for i in range(len(query)):
            if maxs[i] != mins[i]:
                value = (query[i] - mins[i]) / (maxs[i] - mins[i])
            else:
                value = 0
            normalized_query.append(value)

        k = int(input("Enter K value: "))

        print("\nDistance Metric:")
        print("1. Euclidean")
        print("2. Manhattan")

        r_val = 2 if input("Choice: ") == "1" else 1

        print("\nVoting Method:")
        print("1. Unweighted")
        print("2. Weighted")

        v_choice = input("Choice: ")

        knn(processed_data, normalized_query, k, r_val, v_choice)


# =====================================
# RUN PROGRAM
# =====================================
if __name__ == "__main__":
    main()