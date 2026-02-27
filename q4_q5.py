import random
import time
from collections import defaultdict

print("="*60)
print("Loading MovieLens Data...")
# Load data from the unzipped folder
user_movies = defaultdict(set)
with open('ml-100k/u.data', 'r') as f:
    for line in f:
        parts = line.strip().split('\t')
        if len(parts) >= 2:
            u, m = int(parts[0]), int(parts[1])
            user_movies[u].add(m)

users = sorted(list(user_movies.keys()))
n_users = len(users)
print(f"Loaded {n_users} users.")

print("\nComputing Exact Jaccard Similarities (This takes a few seconds)...")
exact_sims = {}
true_pairs_05 = set()
true_pairs_06 = set()

# Precomputing exact similarities for all pairs
for i in range(n_users):
    for j in range(i + 1, n_users):
        u1, u2 = users[i], users[j]
        s1, s2 = user_movies[u1], user_movies[u2]
        # Jaccard formula
        sim = len(s1.intersection(s2)) / len(s1.union(s2))
        exact_sims[(u1, u2)] = sim
        if sim >= 0.5:
            true_pairs_05.add((u1, u2))
        if sim >= 0.6:
            true_pairs_06.add((u1, u2))

print("="*60)
print("Q4: Exact Jaccard Pairs (Similarity >= 0.5)")
print("="*60)
if len(true_pairs_05) == 0:
    print("No pairs found with exact similarity >= 0.5")
else:
    for p in true_pairs_05:
        print(f"User {p[0]:<3} & User {p[1]:<3} | Sim: {exact_sims[p]:.4f}")

# Function to generate Min-Hash Signatures
def generate_signatures(t):
    m = 10007 # Large prime
    a = [random.randint(1, m-1) for _ in range(t)]
    b = [random.randint(0, m-1) for _ in range(t)]
    
    sigs = {}
    for u in users:
        movies = user_movies[u]
        sig = [float('inf')] * t
        for movie in movies:
            for i in range(t):
                h = (a[i] * movie + b[i]) % m
                if h < sig[i]:
                    sig[i] = h
        sigs[u] = sig
    return sigs

print("\n" + "="*60)
print("Q4: Min-Hashing Averages over 5 Runs (Target >= 0.5)")
print("="*60)
print(f"{'t (Hash Funcs)':<15} | {'Avg False Positives':<20} | {'Avg False Negatives':<20}")
print("-" * 60)

t_values = [50, 100, 200]
for t in t_values:
    avg_fp, avg_fn = 0, 0
    runs = 5
    for run in range(runs):
        sigs = generate_signatures(t)
        est_pairs = set()
        
        for i in range(n_users):
            u1 = users[i]
            sig1 = sigs[u1]
            for j in range(i+1, n_users):
                u2 = users[j]
                sig2 = sigs[u2]
                
                # Estimate sim by counting matches
                matches = sum(1 for k in range(t) if sig1[k] == sig2[k])
                if (matches / t) >= 0.5:
                    est_pairs.add((u1, u2))
        
        fp = len(est_pairs - true_pairs_05)
        fn = len(true_pairs_05 - est_pairs)
        avg_fp += fp
        avg_fn += fn
        
    print(f"{t:<15} | {avg_fp/runs:<20.1f} | {avg_fn/runs:<20.1f}")

print("\n" + "="*60)
print("Q5: LSH Averages over 5 Runs (Target >= 0.6)")
print("="*60)
# (r, b, t) configs given in assignment
configs = [(5, 10, 50), (5, 20, 100), (5, 40, 200), (10, 20, 200)]
print(f"{'Configuration':<25} | {'Avg False Positives':<20} | {'Avg False Negatives':<20}")
print("-" * 60)

for r, b, t in configs:
    avg_fp, avg_fn = 0, 0
    runs = 5
    for run in range(runs):
        sigs = generate_signatures(t)
        candidates = set()
        
        # Hashing to buckets per band
        for band in range(b):
            buckets = defaultdict(list)
            start = band * r
            end = start + r
            for u in users:
                band_sig = tuple(sigs[u][start:end])
                buckets[band_sig].append(u)
            
            for bucket_users in buckets.values():
                if len(bucket_users) > 1:
                    for i in range(len(bucket_users)):
                        for j in range(i+1, len(bucket_users)):
                            u1, u2 = sorted((bucket_users[i], bucket_users[j]))
                            candidates.add((u1, u2))
        
        fp = len(candidates - true_pairs_06)
        fn = len(true_pairs_06 - candidates)
        avg_fp += fp
        avg_fn += fn
    
    print(f"r={r:<2}, b={b:<2}, t={t:<3}          | {avg_fp/runs:<20.1f} | {avg_fn/runs:<20.1f}")
print("="*60)
