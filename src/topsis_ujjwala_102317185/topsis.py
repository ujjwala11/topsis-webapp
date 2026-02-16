import sys
import pandas as pd
import numpy as np

def show_error(message):
    raise Exception(message)



def validate_arguments(args):
    if len(args) != 5:
        show_error(
            "Usage: python <program.py> <InputDataFile> <Weights> <Impacts> <OutputResultFileName>"
        )
    return args[1], args[2], args[3], args[4]


def calculate_topsis(input_file, weights_str, impacts_str, output_file):

    # ✅ Read file
    try:
        if input_file.endswith(".csv"):
            data = pd.read_csv(input_file)
        elif input_file.endswith(".xlsx"):
             data = pd.read_excel(input_file, engine="openpyxl")

        else:
            show_error("File must be CSV or XLSX")

    except FileNotFoundError:
        show_error("File not found.")
    except Exception:
        show_error("Error reading file.")

    # ✅ Validate column count
    if data.shape[1] < 3:
        show_error("Input file must contain three or more columns.")

    # ✅ Validate numeric columns
    for col in data.columns[1:]:
        if not pd.api.types.is_numeric_dtype(data[col]):
            show_error("All columns except first must contain numeric values.")

    # ✅ Process weights and impacts
    weights = weights_str.split(',')
    impacts = impacts_str.split(',')

    if len(weights) != len(impacts) or len(weights) != (data.shape[1] - 1):
        show_error("Number of weights and impacts must match criteria columns.")

    try:
        weights = np.array([float(w) for w in weights])
    except:
        show_error("Weights must be numeric and comma separated.")

    for impact in impacts:
        if impact not in ['+', '-']:
            show_error("Impacts must be '+' or '-'.")

    # ✅ Extract matrix
    matrix = data.iloc[:, 1:].values

    # ✅ Step 1: Normalize
    norm = np.sqrt((matrix ** 2).sum(axis=0))
    normalized = matrix / norm

    # ✅ Step 2: Weight
    weighted = normalized * weights

    # ✅ Step 3: Ideal best and worst
    ideal_best = []
    ideal_worst = []

    for i in range(len(impacts)):
        if impacts[i] == '+':
            ideal_best.append(weighted[:, i].max())
            ideal_worst.append(weighted[:, i].min())
        else:
            ideal_best.append(weighted[:, i].min())
            ideal_worst.append(weighted[:, i].max())

    ideal_best = np.array(ideal_best)
    ideal_worst = np.array(ideal_worst)

    # ✅ Step 4: Distance calculation
    dist_best = np.sqrt(((weighted - ideal_best) ** 2).sum(axis=1))
    dist_worst = np.sqrt(((weighted - ideal_worst) ** 2).sum(axis=1))

    # ✅ Step 5: Score
    score = dist_worst / (dist_best + dist_worst)

    # ✅ Step 6: Rank
    rank = score.argsort()[::-1] + 1

    # ✅ Add results
    data["Topsis Score"] = score
    data["Rank"] = rank

    # ✅ Save output
    data.to_csv(output_file, index=False)

    print("TOPSIS completed successfully.")
    print("Output saved to:", output_file)

def topsis(input_file, weights, impacts, output_file):
    calculate_topsis(input_file, weights, impacts, output_file)

def main():
    input_file, weights, impacts, output_file = validate_arguments(sys.argv)
    calculate_topsis(input_file, weights, impacts, output_file)


if __name__ == "__main__":
    main()
