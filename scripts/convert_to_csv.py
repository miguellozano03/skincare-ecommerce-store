from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent

path = BASE_DIR / "dataset" / "raw" / "skincare_beauty_ecommerce.xlsx"
output = BASE_DIR / "dataset" / "processed"

def to_csv(path: str, output_path: str):
    """Converts a pandas dataframe into a csv file"""
    df: pd.DataFrame = pd.read_excel(path, sheet_name="data", engine="openpyxl")

    nulls: int = df.isnull().sum().sum()
    duplicates: int = df.duplicated().sum()

    if nulls + duplicates > 0:
        raise ValueError(
            f"The dataframe contains {nulls} nulls and"
            f"{duplicates} duplicates. Please clean the data first.")
    
    output_file: Path = Path(output_path) / "data.csv"

    df.to_csv(output_file, index=False, decimal=".")
    return output_file


csv_path = to_csv(path=path, output_path=output)
print(csv_path)
    

