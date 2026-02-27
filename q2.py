import random
import time

def read_doc(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        return f.read().strip()

def get_char_kgrams(text, k):
    return set(text[i:i+k] for i in range(len(text)-k+1))

docs = {"D1": read_doc("minhash/D1.txt"), "D2": read_doc("minhash/D2.txt")}
char3_D1 = get_char_kgrams(docs["D1"], 3)
char3_D2 = get_char_kgrams(docs["D2"], 3)

vocab = list(char3_D1.union(char3_D2))
gram_to_id = {gram: idx for idx, gram in enumerate(vocab)}

# Exact Jaccard to calculate error
exact_sim = len(char3_D1.intersection(char3_D2)) / len(char3_D1.union(char3_D2))

def minhash_experiment(t, m=10007):
    # Setting seed to ensure randomness but consistent results per run
    random.seed(t) 
    a = [random.randint(1, m-1) for _ in range(t)]
    b = [random.randint(0, m-1) for _ in range(t)]

    def get_sig(doc_kgrams):
        sig = [float('inf')] * t
        for gram in doc_kgrams:
            x = gram_to_id[gram]
            for i in range(t):
                hash_val = (a[i] * x + b[i]) % m
                if hash_val < sig[i]:
                    sig[i] = hash_val
        return sig

    start_time = time.time()
    sig1 = get_sig(char3_D1)
    sig2 = get_sig(char3_D2)
    matches = sum(1 for i, j in zip(sig1, sig2) if i == j)
    approx_sim = matches / t
    exec_time = time.time() - start_time
    
    error = abs(exact_sim - approx_sim)
    return approx_sim, error, exec_time

print("="*65)
print("Q2: Min-Hashing Experiments (m > 10,000) for D1 & D2")
print(f"Exact Jaccard Similarity (Baseline) = {exact_sim:.4f}")
print("="*65)
print(f"{'t-value':<10} | {'Approx Sim':<12} | {'Error':<10} | {'Time (seconds)':<15}")
print("-" * 65)

# Running for required t-values AND some larger ones for justification
t_values = [20, 60, 150, 300, 600, 1000, 2000, 5000]

for t in t_values:
    approx_sim, error, exec_time = minhash_experiment(t)
    print(f"{t:<10} | {approx_sim:<12.4f} | {error:<10.4f} | {exec_time:<15.4f}")

print("-" * 65)
print("\nSuggestion for Q2B justification:")
print("Look at the output table. A good value for 't' is where the Error becomes")
print("very low (e.g., < 0.01) but the Time is still a fraction of a second.")
print("Usually, t = 300 or 600 provides a great balance of accuracy and speed.")
