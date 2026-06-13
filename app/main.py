from utils.loader import load_sequences
from analyzer import analyze_sequence

data = load_sequences("../data/dna_sequences.csv")

for sample_id, sequence in data:
    analyze_sequence(sample_id, sequence)