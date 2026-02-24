import requests
from concurrent.futures import ThreadPoolExecutor
import time
from collections import Counter

URL = "http://localhost:8080"
TOTAL_REQS = 100
CONCURRENCY = 20

results = Counter()

def call_app(id):
    start_time = time.time()
    try:
        # Timeout do Python um pouco maior que o do Envoy para não haver conflito
        resp = requests.get(URL, timeout=30) 
        duration = time.time() - start_time
        
        status = resp.status_code
        results[status] += 1
        
        # Log visual para acompanhar o "disjuntor" abrindo
        if status == 200:
            print(f"Req {id}: ✅ Sucesso ({duration:.2f}s)")
        elif status == 504 or status == 503:
            print(f"Req {id}: 🛡️ Envoy Protegeu ({duration:.2f}s)")
        else:
            print(f"Req {id}: ❓ Status {status}")
            
    except Exception:
        results["TIMEOUT_PYTHON"] += 1
        print(f"Req {id}: ❌ Falha Crítica (Timeout Python)")

print(f"🚀 Iniciando Estresse de Elite no TJMG com Concorrência Real...")
start_test = time.time()

# ThreadPoolExecutor é muito mais eficiente que gerenciar threads manualmente
with ThreadPoolExecutor(max_workers=CONCURRENCY) as executor:
    executor.map(call_app, range(TOTAL_REQS))

total_duration = time.time() - start_test

print("\n" + "="*30)
print("📊 RESUMO DE RESILIÊNCIA")
print(f"Duração Total: {total_duration:.2f} segundos")
print(f"Sucessos (SICC OK): {results[200]}")
print(f"Proteções (Envoy): {results[503] + results[504]}") # 503 também é proteção (Circuit Breaker)
print(f"Falhas Críticas: {results['TIMEOUT_PYTHON']}")
print("="*30)
if results['TIMEOUT_PYTHON'] == 0:
    print("🏆 Vitória! O Envoy evitou que o JBoss travasse.")
else:
    print("⚠️ Atenção: O Python ainda está atingindo timeout. Ajuste o Bulkhead.")