# CSL7110 Assignment 2 - Min-Hashing and LSH

**Author:** Akshat Jain  
**Roll Number:** M25CSA003  

## Description
This repository contains the Python code for Assignment 2 of the CSL7110 course. The assignment covers the implementation and analysis of k-Grams, Jaccard Similarity, Min-Hashing, and Locality Sensitive Hashing (LSH).

## Files Included
* `q1.py`: Constructs k-grams (character and word level) and computes exact vs. approximate Jaccard similarity for given documents.
* `q2.py`: Evaluates Min-Hashing performance (accuracy and execution time) across different values of hash functions ($t$).
* `q3.py`: Calculates the best band ($r$) and row ($b$) configurations for LSH based on a target similarity threshold.
* `q4_q5.py`: Downloads and processes the MovieLens 100k dataset to find similar users using Exact Jaccard, Min-Hashing, and LSH.

## How to Run
Ensure you have Python 3 installed. You can run any script from the terminal:
```bash
python3 q1.py
python3 q2.py
python3 q3.py
python3 q4_q5.py
