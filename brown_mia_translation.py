import helper
def transcription(dna):
    mrna = dna.replace("T", "U")
    complementary = ""

    for nucleotide in mrna:
        if nucleotide == "A":
            complementary += "U"
        elif nucleotide == "U":
            complementary += "A"
        elif nucleotide == "C":
            complementary += "G"
        elif nucleotide == "G":
            complementary += "C"

    return complementary


def translation(mrna):
    triplets = []

    for i in range(0, len(mrna), 3):
        triplets.append(mrna[i:i + 3])

    protein = ''

    for triplet in triplets:
        if triplet in helper.amino_acids:
            amino_acid = helper.amino_acids[triplet]
            protein += amino_acid + ''

            if amino_acid == "STOP":
                break

    return protein


dna = "TACGCAGAAAAAAATACAGCGGGGTTGTTGGTCATTAGTCTGAATT"

print("DNA Sequence")
print(dna)
print()

mrna = transcription(dna)
print("mRNA Sequence")
print(mrna)
print()

protein = translation(mrna)
print("Protein Sequence")
print(" ".join(protein))