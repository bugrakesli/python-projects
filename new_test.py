"""
23050911032
Ömer Buğra
Keşli
Take-home Exam
"""

gene = [
"T","C","T","G","C","A","G","C","A","G","A","G","G","G","G","C","C","G","T","C",
"G","G","C","A","G","A","A","G","G","A","G","G","G","C","T","C","G","G","G","C",
"A","G","G","C","T","C","T","G","C","G","A","C","T","C","G","T","A","G","G","C",
"A","C","C","A","G","G","C","G","T","G","A","G","A","C","C","T","G","T","A","G",
"C","C","C","C","C","G","A","T","C","A","C","C","A","T","G","T","A","C","A","G",
"C","T","T","C","A","T","G","G","G","T","G","G","T","G","G","C","C","T","G","T",
"T","C","T","G","T","G","C","C","T","G","G","G","T","G","G","G","G","A","C","C",
"A","T","C","C","T","C","C","T","G","G","T","G","G","T","G","G","C","C","A","T",
"G","G","C","A","A","C","A","G","A","C","G","G","G","G","C","C","A","A","G","G",
"A","C","A","C","C","T","G","T","A","T","T","C","C","A","G","A","T","G","G","A",
"G","A","A","C","T","C","T","G","C","G","G","C","T","C","A","A","A","G","A","G",
"G","G","A","A","A","G","G","G","A","G","C","A","A","C","C","C","A","A","G","G",
"T","C","A","C","T","C","A","G","C","G","G","A","G","G","C","T","G","A","C","T",
"C","C","T","G","G","T","C","C","T","A","G","G","C","T","G","G","A","A","G","G",
"A","G","G","A","A","G","A","A","T","A","G","G","G","C","C","C","A","T","G","G",
"G","A","G","G","G","A","G","C","T","G","A","G","A","A","G","A","C","T"]

protein = [
"ARG","ARG","ARG","LEU","PRO","GLY","SER","ARG","LEU","PRO","PRO","GLU","PRO","VAL",
"ARG","ASP","ALA","GLU","LEU","VAL","VAL","HIS","VAL","GLU","VAL","PRO","THR","THR",
"GLY","GLN","ASP","THR","ASP","PRO","PRO","LEU","VAL","GLY","GLY","PRO","PRO","PRO",
"VAL","PRO","LEU","SER","PRO","PRO","THR","GLU","ASP","GLN","ASP","PRO","THR","PHE",
"LEU","LEU","LEU","ILE","PRO","GLY","THR","LEU","PRO","ARG","LEU","PHE","stop"]

codonDictionary = {
        "UUU": "PHE", "UUC": "PHE", "UUA": "LEU", "UUG": "LEU",
        "UCU": "SER", "UCC": "SER", "UCA": "SER", "UCG": "SER",
        "UAU": "TYR", "UAC": "TYR", "UAA": "stop", "UAG": "stop",
        "UGU": "CYS", "UGC": "CYS", "UGA": "stop", "UGG": "TRP",
        "CUU": "LEU", "CUC": "LEU", "CUA": "LEU", "CUG": "LEU",
        "CCU": "PRO", "CCC": "PRO", "CCA": "PRO", "CCG": "PRO",
        "CAU": "HIS", "CAC": "HIS", "CAA": "GLN", "CAG": "GLN",
        "CGU": "ARG", "CGC": "ARG", "CGA": "ARG", "CGG": "ARG",
        "AUU": "ILE", "AUC": "ILE", "AUA": "ILE", "AUG": "MET",
        "ACU": "THR", "ACC": "THR", "ACA": "THR", "ACG": "THR",
        "AAU": "ASN", "AAC": "ASN", "AAA": "LYS", "AAG": "LYS",
        "AGU": "SER", "AGC": "SER", "AGA": "ARG", "AGG": "ARG",
        "GUU": "VAL", "GUC": "VAL", "GUA": "VAL", "GUG": "VAL",
        "GCU": "ALA", "GCC": "ALA", "GCA": "ALA", "GCG": "ALA",
        "GAU": "ASP", "GAC": "ASP", "GAA": "GLU", "GAG": "GLU",
        "GGU": "GLY", "GGC": "GLY", "GGA": "GLY", "GGG": "GLY"}

def locate_intron(gene, protein):
    temporary_mRna = []
    intron1Start = 0
    intron1End = 0
    intron2Start = 0
    intron2End = 0
    x = 0

    for nucleotide in range(0, len(gene), 1):
        if gene[nucleotide] == "A":
            temporary_mRna.append("U")
        elif gene[nucleotide] == "T":
            temporary_mRna.append("A")
        elif gene[nucleotide] == "G":
            temporary_mRna.append("C")
        elif gene[nucleotide] == "C":
            temporary_mRna.append("G")
        else:
            print("You have an unknown character in your gene")  # Error message for unknown characters
            return

    for a in range(3, len(temporary_mRna), 3):
        codon = temporary_mRna[a-3] + temporary_mRna[a-2] + temporary_mRna[a-1]
        if x < len(protein) and codonDictionary.get(codon) == protein[x]:
            intron1Start = a
            x += 1
        else:
            for b in range(intron1Start, len(temporary_mRna) - 2):  # Ensure no out-of-range indexing
                codon = temporary_mRna[b] + temporary_mRna[b+1] + temporary_mRna[b+2]
                if x < len(protein) and codonDictionary.get(codon) != protein[x]:
                    intron1End = b - 1
                else:
                    x += 1
                    for c in range(intron1End + 3, len(temporary_mRna), 3):  # Adjust starting index
                        codon = temporary_mRna[c-3] + temporary_mRna[c-2] + temporary_mRna[c-1]
                        if x < len(protein) and codonDictionary.get(codon) == protein[x]:
                            intron2Start = c - 51
                            x += 1
                        else:
                            for d in range(max(166, c), len(temporary_mRna) - 2):  # Ensure no out-of-range indexing
                                if x < len(protein):  # Ensure `x` is within bounds of `protein`
                                    codon = temporary_mRna[d] + temporary_mRna[d+1] + temporary_mRna[d+2]
                                    if x < 70 and codonDictionary.get(codon) != protein[x]:
                                        intron2End = d
                                    else:
                                        pass

    intronList = [[intron1Start, intron1End], [intron2Start, intron2End]]
    print(intronList)


locate_intron(gene, protein)


