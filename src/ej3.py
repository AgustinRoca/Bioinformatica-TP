import argparse

from Bio import SeqIO
from Bio.Align import PairwiseAligner, substitution_matrices


def make_aligner() -> PairwiseAligner:
    '''Global protein alignment with EMBOSS needle's defaults: BLOSUM62, gap open 10, gap extend 0.5, free end gaps'''
    aligner = PairwiseAligner()
    aligner.mode = 'global'
    aligner.substitution_matrix = substitution_matrices.load('BLOSUM62')
    aligner.open_gap_score = -10
    aligner.extend_gap_score = -0.5
    aligner.end_gap_score = 0
    return aligner

def identity(alignment) -> float:
    '''Percentage of alignment columns (gaps included) where both sequences have the same residue'''
    target, query = alignment[0], alignment[1]
    same = sum(1 for a, b in zip(target, query) if a == b and a != '-')
    return 100 * same / len(target)

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Ejercicio 3. Proteins FASTA -> pairwise alignments of every sequence against the first one')
    parser.add_argument('-i', metavar='FASTA_FILE', help='Input FASTA file (default = sequences/fasta/msa_input.fasta)', default='sequences/fasta/msa_input.fasta')
    parser.add_argument('-o', metavar='MSA_FILE', help='Output alignments file (TXT) (default = sequences/results/msa_results.txt)', default='sequences/results/msa_results.txt')
    args = parser.parse_args()

    sequences = list(SeqIO.parse(args.i, 'fasta'))
    reference = sequences[0]
    aligner = make_aligner()
    with open(args.o, 'w') as save_file:
        for sequence in sequences[1:]:
            alignment = aligner.align(reference.seq, sequence.seq)[0] # One of the best alignments
            save_file.write(f'target: {reference.id}\nquery:  {sequence.id}\n')
            save_file.write(f'score: {alignment.score:g}, identity: {identity(alignment):.1f}%\n\n')
            save_file.write(str(alignment))
            save_file.write('\n')
