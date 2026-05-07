# Benchmark results

Project code: products-s18

- REST  (1000 requests): 58.5067 sec
- gRPC  (1000 requests): 0.4937 sec

gRPC показывает меньшую задержку и более высокую пропускную способность благодаря HTTP/2 и бинарному формату передачи данных.
