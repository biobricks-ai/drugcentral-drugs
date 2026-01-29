import gzip
import pandas as pd
from rdkit import Chem
from rdkit.Chem import PandasTools
import os

input_path = "download/structures.molV2.sdf.gz"
output_path = "brick/data.parquet"

os.makedirs(os.path.dirname(output_path), exist_ok=True)

data = []

# Using ForwardSDMolSupplier with gzip
with gzip.open(input_path, 'rb') as f:
    suppl = Chem.ForwardSDMolSupplier(f)
    for mol in suppl:
        if mol is None:
            continue
        
        props = mol.GetPropsAsDict()
        
        # Add SMILES
        try:
            smiles = Chem.MolToSmiles(mol)
            props['smiles'] = smiles
        except:
            props['smiles'] = None
            
        data.append(props)

df = pd.DataFrame(data)

# Normalize column names?
# Usually good practice to lowercase and replace spaces
df.columns = [c.lower().replace(' ', '_') for c in df.columns]

# Save to parquet
df.to_parquet(output_path, index=False)

print(f"Processed {len(df)} records. Saved to {output_path}")
