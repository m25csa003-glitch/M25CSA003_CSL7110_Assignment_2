import math

# Q3A: Finding best r (bands) and b (functions per band)
t = 160
tau = 0.7

print("="*60)
print("Q3A: Estimating best b and r for LSH")
print("="*60)
# We need r * b = 160
# Threshold tau is approximately (1/r)^(1/b) based on the S-curve formula
best_r, best_b = 0, 0
min_diff = float('inf')

print(f"Target Threshold (tau): {tau}")
print(f"{'r (bands)':<12} | {'b (functions/band)':<20} | {'Est. Threshold':<15}")
print("-" * 60)

for b in range(1, t + 1):
    if t % b == 0:
        r = t // b
        # Calculate estimated threshold where f(s) is approx 0.5
        est_tau = (1/r)**(1/b) if r > 1 else 0 
        print(f"{r:<12} | {b:<20} | {est_tau:<15.4f}")
        
        diff = abs(est_tau - tau)
        if diff < min_diff:
            min_diff = diff
            best_r = r
            best_b = b

print("-" * 60)
print(f"Best values chosen: r = {best_r}, b = {best_b}")
print(f"Because the estimated threshold {(1/best_r)**(1/best_b):.4f} is closest to {tau}.")

# Q3B: Probabilities of each pair being estimated with similarity > tau
print("\n" + "="*60)
print("Q3B: Probability of each pair being a candidate f(s)")
print("="*60)

# Exact 3-gram similarities from Q1 output
similarities = {
    ("D1", "D2"): 0.9780,
    ("D1", "D3"): 0.5804,
    ("D1", "D4"): 0.3051,
    ("D2", "D3"): 0.5680,
    ("D2", "D4"): 0.3059,
    ("D3", "D4"): 0.3121
}

# The S-curve probability function given in the assignment
def prob_candidate(s, r, b):
    return 1 - (1 - s**b)**r

print(f"{'Pair':<10} | {'Exact Sim (s)':<15} | {'Probability f(s)':<15}")
print("-" * 60)
for pair, s in similarities.items():
    prob = prob_candidate(s, best_r, best_b)
    print(f"{pair[0]} vs {pair[1]:<2} | {s:<15.4f} | {prob:<15.6f}")
