import os
import json
import pandas as pd

mapping_files_to_parameter = {
    "census": "DP05",
    "economical": "S0802",
    "private_insurance": "S2703",
    "public_insurance": "S2704",
}

if __name__ == "__main__":
    glosary = {}

    for file_parameter, file_code in mapping_files_to_parameter.items():
        file_path = f"data/USA/glosary/{file_code}-Column-Metadata.csv"
        if os.path.exists(file_path):
            df = pd.read_csv(f"data/USA/glosary/{file_code}-Column-Metadata.csv")
            
            # Get estimation columns (those ending with 'E')
            estimation_columns = df[
                (df["Column Name"].str[-1] == "E") & (df["Column Name"].str.strip() != "NAME")
            ]["Column Name"].tolist()
            glosary[file_parameter] = estimation_columns
        else:
            print(f"File not found: {file_path}")
    
    with open("preprocessing/glosary/USA/demographic_columns.json", "w") as f:
        json.dump(glosary, f, indent=4)