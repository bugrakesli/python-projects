"""
Student Number: 24050911035
Name: Onur
Surname: Eroğlu
Takehome Exam
"""

d1={"UUU":"PHE","UUC":"PHE","UUA":"LEU","UUG":"LEU","CUU":"LEU","CUC":"LEU","CUA":"LEU","CUG":"LEU","AUU":"ILE","AUC":"ILE",
    "AUA":"ILE","AUG":"MET","GUU":"VAL","GUC":"VAL","GUA":"VAL","GUG":"VAL","UCU":"SER","UCC":"SER","UCA":"SER","UCG":"SER",
    "AGU":"SER","AGC":"SER","CCU":"PRO","CCC":"PRO","CCA":"PRO","CCG":"PRO","ACU":"THR","ACC":"THR","ACA":"THR","ACG":"THR",
    "GCU":"ALA","GCC":"ALA","GCA":"ALA","GCG":"ALA","UAU":"TYR","UAC":"TYR","CAU":"HIS","CAC":"HIS","CAA":"GLN","CAG":"GLN",
    "AAU":"ASN","AAC":"ASN","AAA":"LYS","AAG":"LYS","GAU":"ASP","GAC":"ASP","GAA":"GLU","GAG":"GLU","UGU":"CYS","UGC":"CYS",
    "UGG":"TRP","CGU":"ARG","CGC":"ARG","CGA":"ARG","CGG":"ARG","AGA":"ARG","AGG":"ARG","GGU":"GLY","GGC":"GLY","GGA":"GLY",
    "GGG":"GLY","UAA":"stop","UAG":"stop","UGA":"stop"}

protein = ["ARG","ARG","ARG","LEU","PRO","GLY","SER","ARG","LEU","PRO","PRO","GLU","PRO","VAL","ARG","ASP","ALA","GLU",
           "LEU","VAL","VAL","HIS","VAL","GLU","VAL","PRO","THR","THR","GLY","GLN","ASP","THR","ASP","PRO","PRO","LEU",
           "VAL","GLY","GLY","PRO","PRO","PRO","VAL","PRO","LEU","SER","PRO","PRO","THR","GLU","ASP","GLN","ASP","PRO",
           "THR","PHE","LEU","LEU","LEU","ILE","PRO","GLY","THR","LEU","PRO","ARG","LEU","PHE","stop"]

gene = ["T","C","T","G","C","A","G","C","A","G","A","G","G","G","G","C","C","G","T","C","G","G","C","A","G","A","A","G","G",
        "A","G","G","G","C","T","C","G","G","G","C","A","G","G","C","T","C","T","G","C","G","A","C","T","C","G","T","A","G",
        "G","C","A","C","C","A","G","G","C","G","T","G","A","G","A","C","C","T","G","T","A","G","C","C","C","C","C","G","A",
        "T","C","A","C","C","A","T","G","T","A","C","A","G","C","T","T","C","A","T","G","G","G","T","G","G","T","G","G","C",
        "C","T","G","T","T","C","T","G","T","G","C","C","T","G","G","G","T","G","G","G","G","A","C","C","A","T","C","C","T",
        "C","C","T","G","G","T","G","G","T","G","G","C","C","A","T","G","G","C","A","A","C","A","G","A","C","G","G","G","G",
        "C","C","A","A","G","G","A","C","A","C","C","T","G","T","A","T","T","C","C","A","G","A","T","G","G","A","G","A","A",
        "C","T","C","T","G","C","G","G","C","T","C","A","A","A","G","A","G","G","G","A","A","A","G","G","G","A","G","C","A",
        "A","C","C","C","A","A","G","G","T","C","A","C","T","C","A","G","C","G","G","A","G","G","C","T","G","A","C","T","C",
        "C","T","G","G","T","C","C","T","A","G","G","C","T","G","G","A","A","G","G","A","G","G","A","A","G","A","A","T","A",
        "G","G","G","C","C","C","A","T","G","G","G","A","G","G","G","A","G","C","T","G","A","G","A","A","G","A","C","T"]

def locate_intron(gene, protein):
    k=0
    m=0
    n=0
    c1=0
    c2=0
    l1=[]
    introns=[]
    i1=[]
    i2=[]
    b=0
    a=0
    
    rna=[]
    for i in gene:
        if i=="A":
            rna.append("U")
        elif i=="T":
            rna.append("A")
        elif i=="G":
            rna.append("C")
        elif i=="C":
            rna.append("G")
    
    
    while n<len(protein) and m<len(gene)-2:
        if d1[rna[m]+rna[m+1]+rna[m+2]]==protein[n]:
            m+=3
            n+=1
        elif d1[rna[m]+rna[m+1]+rna[m+2]]!=protein[n]:
            l1.append(m)
            m+=1
    
    for i in range(1,len(l1)):
        if l1[i]-l1[i-1]==4:
            k+=1
    
    if k!=0:
        for i in range(1,len(l1)):
            if l1[i]-l1[i-1]>4:
                c2=c1
                a=l1[i-1]
                b=l1[i]
            if l1[i]-l1[i-1]==1:
                pass
            elif l1[i]-l1[i-1]==4:
                c1+=1
        c1=c1-c2
        i1.append(l1[0])
        i1.append(a-(c2*3))
        i2.append(b-c2*3)
        i2.append(l1[-1]-(c1*3)-c2*3)
        introns.append(i1)
        introns.append(i2)
    
    if k==0:
        for i in range(1,len(l1)):
            if l1[i]-l1[i-1]>1:
                a=l1[i-1]
                b=l1[i]
        i1.append(l1[0])
        i1.append(a)
        i2.append(b)
        i2.append(l1[-1])
        introns.append(i1)
        introns.append(i2)
    return introns
print(locate_intron(gene,protein))






