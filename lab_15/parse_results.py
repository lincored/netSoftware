import re
import json
import pandas as pd
import matplotlib.pyplot as plt

def parse_wrk(filename):
    with open(filename, 'r') as f:
        content = f.read()
    rps = float(re.search(r'Requests/sec:\s*([\d.]+)', content).group(1))
    p95 = float(re.search(r'Latency 95%:\s*([\d.]+)', content).group(1))
    return rps, p95

# Пример данных
results = {
    'rest': [(1, 500, 10), (10, 2000, 50), (100, 1500, 500)],
    'grpc': [(1, 800, 5), (10, 5000, 20), (100, 3000, 100)]
}

df_rest = pd.DataFrame(results['rest'], columns=['concurrency', 'rps', 'p95_ms'])
df_grpc = pd.DataFrame(results['grpc'], columns=['concurrency', 'rps', 'p95_ms'])

# График Latency vs RPS
plt.figure(figsize=(10,6))
plt.plot(df_rest['rps'], df_rest['p95_ms'], 'o-', label='REST', linewidth=2)
plt.plot(df_grpc['rps'], df_grpc['p95_ms'], 's-', label='gRPC', linewidth=2)
plt.xlabel('RPS')
plt.ylabel('P95 Latency (ms)')
plt.title('Latency vs Throughput (0.5 CPU limit)')
plt.legend()
plt.grid(True, alpha=0.3)
plt.savefig('latency_vs_rps.png')
plt.show()