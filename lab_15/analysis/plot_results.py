import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("summary.csv")
pivot = df.pivot(index="concurrency", columns="service", values="rps")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# RPS график
pivot.plot(ax=ax1)
ax1.set_title("RPS по Concurrency")
ax1.grid(True)

# Latency симуляция (1/RPS)
ax2.scatter(df[df.service=='REST']['rps'], 1000/df[df.service=='REST']['rps'], label='REST')
ax2.scatter(df[df.service=='gRPC']['rps'], 1000/df[df.service=='gRPC']['rps'], label='gRPC')
ax2.set_xlabel('RPS')
ax2.set_ylabel('Latency (ms)')
ax2.legend()
ax2.grid(True)

plt.tight_layout()
plt.savefig("perf_comparison.png", dpi=300)
plt.show()