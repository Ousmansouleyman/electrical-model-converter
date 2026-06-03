from pathlib import Path
import pandas as pd
import json

DATA_DIR = Path("data")
OUTPUT_DIR = Path("output")
OUTPUT_DIR.mkdir(exist_ok=True)


def convert_buses(buses):
    result = []
    for _, row in buses.iterrows():
        result.append({
            "id": row["bus_id"],
            "name": row["name"],
            "voltage_v": row["voltage_kv"] * 1000
        })
    return result


def convert_lines(lines):
    result = []
    for _, row in lines.iterrows():
        result.append({
            "id": row["line_id"],
            "from_bus": row["from_bus"],
            "to_bus": row["to_bus"],
            "length_km": row["length_km"],
            "R_total_ohm": round(row["r_ohm_per_km"] * row["length_km"], 4),
            "X_total_ohm": round(row["x_ohm_per_km"] * row["length_km"], 4)
        })
    return result


def convert_loads(loads):
    result = []
    for _, row in loads.iterrows():
        result.append({
            "id": row["load_id"],
            "bus_id": row["bus_id"],
            "P_w": row["p_kw"] * 1000,
            "Q_var": row["q_kvar"] * 1000
        })
    return result


def save_network_model(buses, lines, loads):
    model = {
        "network": {
            "buses": buses,
            "lines": lines,
            "loads": loads
        }
    }
    output_path = OUTPUT_DIR / "network_model.json"
    with open(output_path, "w") as f:
        json.dump(model, f, indent=2)
    print("Modèle exporté :", output_path)


def main():
    buses_df = pd.read_csv(DATA_DIR / "buses.csv")
    lines_df = pd.read_csv(DATA_DIR / "lines.csv")
    loads_df = pd.read_csv(DATA_DIR / "loads.csv")

    buses = convert_buses(buses_df)
    lines = convert_lines(lines_df)
    loads = convert_loads(loads_df)

    save_network_model(buses, lines, loads)


if __name__ == "__main__":
    main()