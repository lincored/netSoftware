import pandas as pd
import matplotlib.pyplot as plt
import subprocess
import json
import os

def run_load_tests():
    concurrencies = [1, 10, 50, 100]
    results = {'rest': {}, 'grpc': {}}
    
    for c in concurrencies:
        # Locust REST (30 сек)
        print(f"Testing REST c={c}")
        result = subprocess.run([
            'locust', '-f', 'locustfile.py', 
            '--headless', '-u', str(c), '-r', '10', '-t', '30s',
            '--csv=rest_c' + str(c)
        ], capture_output=True)
        
        # Парсим RPS и P95 (из CSV)
        df = pd.read_csv(f'rest_c{c}_statistics.csv')
        results['rest'][c] = {
            'rps': df['RPS'].mean(),
            'p95': df['95%'].mean()
        }
        
        # ghz для gRPC
        print(f"Testing gRPC c={c}")
        ghz_out = subprocess.run([
            'ghz', '--insecure', '--proto=grpc/user.proto',
            '--call=UserService.GetUser', '--data=\'{"id":1}\'',
            '-c', str(c), '-n', '10000', 'localhost:9090'
        ], capture_output=True, text=True)
        
        # Парсим ghz вывод
        lines = ghz_out.stdout.split('\n')
        rps_line = [l for l in lines if 'Req/Sec' in l][0]
        p95_line = [l for l in lines if 'P95' in l][0]
        results['grpc'][c] = {
            'rps': float(rps_line.split(':')[1].strip().split()[0]),
            'p95': float(p95_line.split(':')[1].strip().split()[0])
        }
    
    return results

# График
def plot_results(results):
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5))
    
    # RPS по concurrency
    rest_c, rest_rps = zip(*results['rest'].items())
    grpc_c, grpc_rps = zip(*results['grpc'].items())
    ax1.plot(rest_c, rest_rps, 'o-', label='REST', linewidth=3)
    ax1.plot(grpc_c, grpc_rps, 's-', label='gRPC', linewidth=3)
    ax1.set_xlabel('Concurrency')
    ax1.set_ylabel('RPS')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Latency vs RPS
    ax2.scatter(rest_rps, [results['rest'][c]['p95'] for c in rest_c], 
               label='REST', s=100)
    ax2.scatter(grpc_rps, [results['grpc'][c]['p95'] for c in grpc_c], 
               label='gRPC', s=100)
    ax2.set_xlabel('RPS')
    ax2.set_ylabel('P95 Latency (ms)')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('perf_comparison.png', dpi=300, bbox_inches='tight')
    plt.show()

if __name__ == '__main__':
    results = run_load_tests()
    plot_results(results)
    
    # Таблица
    df = pd.DataFrame({
        'Service': ['REST', 'gRPC'],
        'Max RPS': [max([v['rps'] for v in results['rest'].values()]),
                   max([v['rps'] for v in results['grpc'].values()])],
        'P95@MaxRPS': [min([results['rest'][c]['p95'] for c in results['rest']]),
                      min([results['grpc'][c]['p95'] for c in results['grpc']])]
    })
    print(df)
    df.to_markdown('results.md')