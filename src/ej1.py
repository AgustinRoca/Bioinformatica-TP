import argparse

from Bio import SeqIO
from Bio.SeqRecord import SeqRecord


def probable_orf(proteins: dict) -> str:
    '''Returns the most probable ORF. This supposes the longest protein is the most probable one'''
    return max(proteins, key=lambda orf: len(proteins[orf]))

def get_longest_protein_by_orf(record: SeqRecord) -> dict:
    '''Returns a dict with keys +1, +2, +3, -1, -2, -3 and, as values, the longest protein in that frame.
    A protein goes from the first M after a stop codon to the next stop codon (or the end of the sequence).
    Frame +n starts at nucleotide n and frame -n at nucleotide n of the reverse complement, as in NCBI ORFfinder and EMBOSS.'''
    proteins = {}
    for strand, nucleotides in [(+1, record.seq), (-1, record.seq.reverse_complement())]:
        for frame in range(1, 4):
            orf = f'{strand * frame:+d}'
            record_to_translate = nucleotides[frame - 1:]

            # Make the sequence length a multiple of 3 (biopython shows warning if not)
            record_to_translate = record_to_translate[:3*(len(record_to_translate) // 3)]

            for protein in record_to_translate.translate().split('*'): # Translate the sequence and split by Stop codons (*)
                start = protein.find('M') # Look for start of protein if exists (M = Start)
                if start == -1:
                    continue
                protein = protein[start:]
                if len(protein) > len(proteins.get(orf, '')): # Register only the longest protein in the ORF
                    proteins[orf] = protein
    return proteins

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Ejercicio 1. Nucleotide GenBank -> Protein FASTA')
    parser.add_argument('-i', metavar='GENBANK_FILE', help='Input GenBank file (default = sequences/genbank/NM_001385125.gb)', default='sequences/genbank/NM_001385125.gb')
    parser.add_argument('-o', metavar='FASTA_FILE', help='Output FASTA file (default = sequences/results/protein.fasta)', default='sequences/results/protein.fasta')
    args = parser.parse_args()

    records = []
    for gb_record in SeqIO.parse(args.i, 'genbank'):
        proteins = get_longest_protein_by_orf(gb_record)
        for orf, protein in proteins.items():
            print(f"{orf}: {len(protein)*3/len(gb_record.seq) * 100:.2f}% of the sequence used for protein")
        selected_orf = probable_orf(proteins)
        records.append(SeqRecord(proteins[selected_orf], id=f'{gb_record.id}_ORF{selected_orf}',
                                 description=f'Protein translated from {gb_record.id} using ORF {selected_orf}.'))
    SeqIO.write(records, args.o, 'fasta')
