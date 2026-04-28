def get_step_activation(yin, threshold):
   return 1 if yin >= threshold else 0

def run_perceptron():
    print("Select Option: \n1) Manual Input \n2) AND Gate \n3) OR Gate ")
    choice = input("Enter choice (1/2/3): ")

    data = []
    num_features = 0

    if choice == '1':
        num_features = int(input("How many input features (n)? "))
        num_points = int(input("How many data points? "))
        for i in range(num_points):
            inputs = []
            for j in range(num_features):
                inputs.append(float(input(f"Enter x{j+1} for point {i+1}: ")))
            target = float(input(f"Enter target for point {i+1}: "))
            data.append((inputs, target))
    elif choice == '2':
        num_features = 2
        data = [([0, 0], 0), ([0, 1], 0), ([1, 0], 0), ([1, 1], 1)]
    elif choice == '3':
        num_features = 2
        data = [([0, 0], 0), ([0, 1], 1), ([1, 0], 1), ([1, 1], 1)]
    else:
        print("Invalid choice!")
        return

    weights = []
    print(f"\nInitializing {num_features} weights:")
    for i in range(num_features):
        weights.append(float(input(f"  Enter initial weight W{i+1}: ")))

    b = float(input("Enter initial bias b: "))
    lr = float(input("Enter learning rate (alpha): "))
    threshold = float(input("Enter threshold (theta): "))
    epochs = int(input("Enter number of epochs: "))


    for ep in range(1, epochs + 1):
        print(f"\nEpoch {ep}:")


        x_headers = [f"x{i+1}" for i in range(num_features)]
        w_headers = [f"W{i+1}" for i in range(num_features)]
        headers = x_headers + ["T", "Yin", "Y"] + w_headers + ["b"]

        header_str = " ".join([f"{h:<7}" for h in headers])
        print(header_str)
        print("-" * len(header_str))

        for inputs, target in data:

            yin = b + sum(x * w for x, w in zip(inputs, weights))

            y = get_step_activation(yin, threshold)
            error = target - y
            if error!=0:
                for i in range(num_features):

                    weights[i] = weights[i] + lr * error * inputs[i]
                b = b + lr * error


            input_vals = [str(x) for x in inputs]
            weight_vals = [str(round(w, 2)) for w in weights]
            row_values = input_vals + [str(target), str(round(yin, 2)), str(y)] + weight_vals + [str(round(b, 2))]
            print(" ".join([f"{v:<7}" for v in row_values]))

    print("\n--- Training Complete ---")
    print("Final Weight Vector:", [round(w, 2) for w in weights])
    print(f"Final Bias: b = {round(b, 2)}")

if __name__ == "__main__":
    run_perceptron()
