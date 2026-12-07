import argparse
import glob
import os
import sys
import xml.etree.ElementTree as ET

from Bio import Entrez


def filter_hits(blast_file: str, pattern: str) -> list:
    '''Returns the BLAST hits whose description contains the pattern (case insensitive).
    A hit can merge several identical database entries; only the first one, whose accession the hit carries, is searched.'''
    xml_root = ET.parse(blast_file).getroot()
    filter_str = pattern.lower()
    data = []
    for protein in xml_root.find('BlastOutput_iterations').iter('Iteration'):
        for hit in protein.find('Iteration_hits').iter('Hit'):
            hit_description = hit.find('Hit_def').text.split(' >')[0]
            if filter_str in hit_description.lower():
                data.append(hit)
    return data

def write_hits(hits: list, output_blast: str):
    with open(output_blast, 'w') as save_file:
        save_file.write('<Hits>\n')
        for hit in hits:
            save_file.write(ET.tostring(hit, encoding='unicode'))
            save_file.write('\n')
        save_file.write('</Hits>\n')

def fetch_fastas(ids: list, output_dir: str):
    '''Downloads each protein's FASTA from NCBI into output_dir/protein_<i>.fasta, replacing the ones of earlier runs'''
    os.makedirs(output_dir, exist_ok=True)
    for old_file in glob.glob(os.path.join(output_dir, 'protein_*.fasta')):
        os.remove(old_file)
    for i, hit_id in enumerate(ids):
        handle = Entrez.efetch(db="protein", id=hit_id, rettype="fasta", retmode="text")
        with open(os.path.join(output_dir, f'protein_{i}.fasta'), 'w') as save_file:
            save_file.write(handle.read())
        handle.close()

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Ejercicio 4. BLAST + Pattern -> FASTAs')
    parser.add_argument('-i', metavar='BLAST_FILE', help='Input BLAST XML file (default = sequences/results/blast.out)', default='sequences/results/blast.out')
    parser.add_argument('-p', metavar='PATTERN', help='PATTERN', required=True)
    parser.add_argument('-ob', metavar='OUTPUT_BLAST_FILE', help='Output Filtered BLAST File (XML) (default = sequences/results/blast_filter.xml)', default='sequences/results/blast_filter.xml')
    parser.add_argument('-od', metavar='OUTPUT_FASTA_DIRECTORY', help='Output FASTAs Directory (default = sequences/results/ej4_fastas)', default='sequences/results/ej4_fastas')
    parser.add_argument('-N', metavar='MAX_RESULTS', type=int, help='Maximum results to return (default = all)')
    args = parser.parse_args()

    # NCBI asks every Entrez user for a contact e-mail
    Entrez.email = os.environ.get('NCBI_EMAIL')
    if not Entrez.email:
        sys.exit('Set the NCBI_EMAIL environment variable to your e-mail address: NCBI asks for one with every request.')

    hits = filter_hits(args.i, args.p)
    if args.N is not None:
        hits = hits[:args.N]
    write_hits(hits, args.ob)
    fetch_fastas([hit.find('Hit_accession').text for hit in hits], args.od)
