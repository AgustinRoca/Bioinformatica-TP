import io
import os
import re
import subprocess
import sys
from pathlib import Path

from ej4 import fetch_fastas, filter_hits

ROOT = Path(__file__).resolve().parents[1]
BLAST = ROOT / 'sequences/results/blast.out'


def accessions(hits):
    return [hit.find('Hit_accession').text for hit in hits]


def test_mouse_hits_match_the_committed_filter():
    committed = re.findall(r'<Hit_accession>([^<]*)', (ROOT / 'sequences/results/blast_filter.xml').read_text())
    assert len(committed) == 59
    assert accessions(filter_hits(BLAST, 'Mus musculus')) == committed


def test_only_the_entry_the_hit_is_named_after_is_searched():
    # The top hit is the human opsin, P03999, merged with identical entries such as the chimpanzee's
    top_hit = re.search(r'<Hit_def>([^<]*)', BLAST.read_text()).group(1)
    assert 'Pan troglodytes' in top_hit
    assert 'P03999' not in accessions(filter_hits(BLAST, 'pan troglodytes'))
    assert 'P03999' in accessions(filter_hits(BLAST, 'homo sapiens'))


def test_fetch_replaces_the_fastas_of_earlier_runs(tmp_path, monkeypatch):
    (tmp_path / 'protein_7.fasta').write_text('old')
    (tmp_path / 'notes.txt').write_text('not ours')
    monkeypatch.setattr('ej4.Entrez.efetch', lambda **kwargs: io.StringIO(f">{kwargs['id']}\nMA\n"))
    fetch_fastas(['P1', 'P2'], tmp_path)
    assert sorted(path.name for path in tmp_path.iterdir()) == ['notes.txt', 'protein_0.fasta', 'protein_1.fasta']
    assert (tmp_path / 'protein_1.fasta').read_text() == '>P2\nMA\n'


def test_needs_a_contact_email():
    env = {key: value for key, value in os.environ.items() if key != 'NCBI_EMAIL'}
    result = subprocess.run([sys.executable, 'src/ej4.py', '-p', 'mus musculus'], cwd=ROOT, env=env, capture_output=True, text=True)
    assert result.returncode != 0
    assert 'NCBI_EMAIL' in result.stderr
