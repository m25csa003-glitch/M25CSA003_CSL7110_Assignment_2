import random

# Helper function to read documents
def read_doc(filename):
    with open(filename, 'r', encoding='utf-8') as f:
        # All documents only have lowercase letters and space
        return f.read().strip()

# Functions to create k-Grams (Duplicates ignored using 'set')
def get_char_kgrams(text, k):
    return set(text[i:i+k] for i in range(len(text)-k+1))

def get_word_kgrams(text, k):
    words = text.split()
    return set(" ".join(words[i:i+k]) for i in range(len(words)-k+1))

# Exact Jaccard Similarity Function
def exact_jaccard(set1, set2):
    if not set1 and not set2: 
        return 1.0
    return len(set1.intersection(set2)) / len(set1.union(set2))

# Load all 4 documents from the minhash directory
docs = {}
for i in range(1, 5):
    docs[f"D{i}"] = read_doc(f"minhash/D{i}.txt")

# Constructing k-grams as requested
char2 = {k: get_char_kgrams(v, 2) for k, v in docs.items()}
char3 = {k: get_char_kgrams(v, 3) for k, v in docs.items()}
word2 = {k: get_word_kgrams(v, 2) for k, v in docs.items()}

# --- QUESTION 1A: Min-Hashing Signature for D1 and D2 using 3-grams ---
# 1. Build a vocabulary of all unique 3-grams across all documents to map them to integers
vocab = list(char3["D1"].union(char3["D2"]).union(char3["D3"]).union(char3["D4"]))
gram_to_id = {gram: idx for idx, gram in enumerate(vocab)}

def minhash_signature(doc_kgrams, t, m=10007): # m is > 10,000 as per instructions
    random.seed(42) # Seed fixed for reproducible outputs
    a = [random.randint(1, m-1) for _ in range(t)]
    b = [random.randint(0, m-1) for _ in range(t)]

    sig = [float('inf')] * t
    for gram in doc_kgrams:
        x = gram_to_id[gram]
        for i in range(t):
            hash_val = (a[i] * x + b[i]) % m
            if hash_val < sig[i]:
                sig[i] = hash_val
    return sig

def approx_jaccard(sig1, sig2):
    matches = sum(1 for i, j in zip(sig1, sig2) if i == j)
    return matches / len(sig1)

print("="*50)
print("Q1A: Approximate Jaccard Similarity (D1 & D2)")
print("="*50)
t_values = [20, 60, 150, 300, 600]
for t in t_values:
    sig1 = minhash_signature(char3["D1"], t)
    sig2 = minhash_signature(char3["D2"], t)
    approx_sim = approx_jaccard(sig1, sig2)
    print(f"t = {t:<4} | Approx Jaccard = {approx_sim:.4f}")

# --- QUESTION 1B: Exact Jaccard for all pairs and all k-gram types ---
print("\n" + "="*50)
print("Q1B: Exact Jaccard Similarity (All Pairs)")
print("="*50)
pairs = [("D1","D2"), ("D1","D3"), ("D1","D4"), ("D2","D3"), ("D2","D4"), ("D3","D4")]

print(f"{'Pair':<10} | {'2-Grams (Char)':<15} | {'3-Grams (Char)':<15} | {'2-Grams (Word)':<15}")
print("-" * 65)
for p1, p2 in pairs:
    j_c2 = exact_jaccard(char2[p1], char2[p2])
    j_c3 = exact_jaccard(char3[p1], char3[p2])
    j_w2 = exact_jaccard(word2[p1], word2[p2])
    print(f"{p1} vs {p2} | {j_c2:<15.4f} | {j_c3:<15.4f} | {j_w2:<15.4f}")
