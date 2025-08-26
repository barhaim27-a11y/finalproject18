def load_data(p):
 import pandas as pd, os
 return pd.read_csv(p) if os.path.exists(p) else pd.DataFrame()
