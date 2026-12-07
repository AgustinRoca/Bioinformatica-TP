from pathlib import Path

import pytest
from Bio import SeqIO
from Bio.Seq import Seq
from Bio.SeqRecord import SeqRecord

from ej1 import get_longest_protein_by_orf, probable_orf

ROOT = Path(__file__).resolve().parents[1]

ORF = 'ATG' + 'GCT' * 10 + 'TAA'  # MAAAAAAAAAA and a stop codon
PROTEIN = 'M' + 'A' * 10


def frames_with_protein(nucleotides):
    proteins = get_longest_protein_by_orf(SeqRecord(Seq(nucleotides)))
    return {orf for orf, protein in proteins.items() if str(protein) == PROTEIN}


@pytest.mark.parametrize('frame', [1, 2, 3])
def test_frame_plus_n_starts_at_nucleotide_n(frame):
    assert frames_with_protein('G' * (frame - 1) + ORF + 'GG') == {f'+{frame}'}


@pytest.mark.parametrize('frame', [1, 2, 3])
def test_frame_minus_n_starts_at_nucleotide_n_of_the_reverse_complement(frame):
    sequence = Seq('G' * (frame - 1) + ORF + 'GG').reverse_complement()
    assert frames_with_protein(str(sequence)) == {f'-{frame}'}


def test_protein_starts_at_the_first_m_after_a_stop():
    proteins = get_longest_protein_by_orf(SeqRecord(Seq('TAA' + 'GCT' + ORF)))
    assert str(proteins['+1']) == PROTEIN


def test_probable_orf_is_the_longest():
    assert probable_orf({'+1': 'MA', '+2': 'MAAA', '-1': 'MAA'}) == '+2'


def test_opsin_is_in_the_frame_getorf_reports():
    record = SeqIO.read(ROOT / 'sequences/genbank/NM_001385125.gb', 'genbank')
    proteins = get_longest_protein_by_orf(record)
    assert probable_orf(proteins) == '+2'
    # getorf translates between stop codons; its ORF [2 - 1048] is frame +2 and ends with our protein
    getorf = next(r for r in SeqIO.parse(ROOT / 'sequences/results/emboss.fasta', 'fasta') if '[2 - 1048]' in r.description)
    assert str(getorf.seq).endswith(str(proteins['+2']))
    assert str(proteins['+2']).startswith('MRKMSEEEFY')
