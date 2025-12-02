import pandas as pd
import torch
import dataframe_image as dfi

results = torch.tensor(
    [
        [0.01, 0.99, 0.03, 0.93, 0.07, 0.54, 0.00, 0.85],
        [1.00, 1.00, 0.58, 0.91, 0.12, 0.62, 0.05, 0.86],
        [1.00, 0.99, 0.08, 0.91, 0.08, 0.57, 0.03, 0.86],
        [1.00, 0.99, 0.69, 0.89, 0.09, 0.56, 0.00, 0.87],
        [1.00, 1.00, 1.00, 0.89, 0.57, 0.56, 0.00, 0.89],
    ]
)
columns1 = [column for column in ["None", "ONION", "BTP", "STRIP"] for _ in range(2)]
columns2 = ["ASR", "CACC"] * 4
rows = ["None", "Char", "Word", "Phrase", "Sentence"]

df = pd.DataFrame(
    results,
    columns=[columns1, columns2],
    index=rows,
)

df.dfi.export("./tulokset.png")
