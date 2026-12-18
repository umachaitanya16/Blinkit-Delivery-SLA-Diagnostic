import sys
sys.path.insert(0, ".")

import helpers
from pathlib import Path

#orders_raw.csv rows = 9060
#sum of items = 37016
#sum of store_id = 59229
#print(reader.columns.tolist())
script_dir = Path(__file__).resolve().parent
file_path = script_dir.parent/'data'/'orders_raw.csv'
output_path = script_dir.parent/'outputs'/'fingerprint.txt'
output_path.parent.mkdir(parents=True, exist_ok=True)

reader = helpers.load_csv(file_path)
fingerprint_output_list =[
  f"{file_path.name} rows = {len(reader)}", 
  f"sum of items = {int(reader['items'].sum())}", 
  f"sum of store_id = {int(reader['store_id'].sum())}"
]
with open(output_path, 'w') as f_out:
    for line in fingerprint_output_list:
        print(line)
        print(line, file=f_out)
    