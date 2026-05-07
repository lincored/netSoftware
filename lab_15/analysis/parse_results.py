import pandas as pd
import os
import re

data = []
for f in os.listdir('.'):
    if f.startswith("rest_c"):
        c = int(re.findall(r'\d+', f)[0])
        data.append(("REST", c, float(open(f).read())))
    if f.startswith("grpc_c"):
        c = int(re.findall(r'\d+', f)[0])
        data.append(("gRPC", c, float(open(f).read())))

df = pd.DataFrame(data, columns=["service","concurrency","rps"])
df.to_csv("summary.csv", index=False)
print(df.pivot(index="concurrency", columns="service", values="rps"))
df.to_markdown("summary.md")