# TP-Bioinformatica

Scripts that solve the exercises of the assignment for Introducción a la Bioinformática (ITBA, first semester of 2022).
The pipeline starts from the GenBank record of the human OPN1SW mRNA (`NM_001385125`): it translates it to a protein,
runs BLAST against Swissprot, aligns sequences, filters BLAST hits by organism and fetches their FASTA files, and finds
PROSITE motifs and ORFs with EMBOSS.

Authors: Agustín Roca ([@AgustinRoca](https://github.com/AgustinRoca)) and Franco Navarro
([@navfran98](https://github.com/navfran98)).

**Status:** finished coursework, not maintained.

## Layout

| Path | Contents |
| --- | --- |
| `src/ej1.py` | GenBank -> protein FASTA (longest ORF of the six frames) |
| `src/ej2.sh` | Protein FASTA -> BLAST XML (local or remote `blastp` against Swissprot) |
| `src/ej3.py` | Pairwise global alignments of `sequences/fasta/msa_input.fasta` against its first sequence |
| `src/ej4.py` | Filters BLAST hits by a pattern in their description and downloads each hit's FASTA from NCBI |
| `src/ej5.sh` | PROSITE motifs with EMBOSS `patmatmotifs` |
| `src/ej5a.sh` | ORFs with EMBOSS `getorf` |
| `sequences/genbank/`, `sequences/fasta/` | Inputs |
| `sequences/results/` | Outputs of a full run, committed for reference |

## Requirements

- Python 3 (tested with 3.12 and 3.13) and `virtualenv`
- [EMBOSS](https://emboss.sourceforge.net/) (`getorf`, `prosextract`, `patmatmotifs`) for exercise 5, e.g.
  `apt install emboss`
- [BLAST+](https://www.ncbi.nlm.nih.gov/books/NBK279690/) in the `blast/` folder for exercise 2 (also for remote BLAST)
- `wget` and internet access for exercises 2 (remote run or database update), 4 and 5

### Installing BLAST+

Download the BLAST+ archive for your system from the
[NCBI FTP](https://ftp.ncbi.nlm.nih.gov/blast/executables/blast+/LATEST/) and extract it into `blast/`, so that
`blast/bin/blastp` exists. For example, on Linux:

```bash
mkdir -p blast/data
tar -xzf ncbi-blast-*-x64-linux.tar.gz -C blast --strip-components=1
```

Local runs of exercise 2 download the Swissprot database into `blast/data` (skip the update with `-s`).

### Virtual environment

```bash
./initVenv.sh       # creates .env/ and installs requirements.txt
source openVenv.sh  # activates it
```

## Run

### All exercises

`make` runs the five exercises in order, feeding each one's output to the next:

- `make all`: downloads PROSITE and runs BLAST locally, updating Swissprot
- `make all remote`: downloads PROSITE and runs BLAST remotely
- `make all no_update`: local BLAST without updating Swissprot, and no PROSITE download
- `make all remote no_update`: remote BLAST, no PROSITE download

Single exercises can be run with `make ej1`, `make ej3`, and so on.

### Each exercise

Every script has a `-h` option that prints its help.

```bash
python src/ej1.py [-i GENBANK_FILE] [-o FASTA_FILE]
./src/ej2.sh [-i FASTA_FILE] [-o OUTPUT_BLAST_FILE] [-s]   # local BLAST
./src/ej2.sh [-i FASTA_FILE] [-o OUTPUT_BLAST_FILE] -r     # remote BLAST
python src/ej3.py [-i FASTA_FILE] [-o MSA_FILE]
python src/ej4.py [-i BLAST_FILE] -p PATTERN [-ob OUTPUT_BLAST_FILE] [-od OUTPUT_FASTA_DIRECTORY] [-N MAX_RESULTS]
./src/ej5a.sh [-i GENBANK_FILE] [-o OUTPUT_FASTA_FILE]
./src/ej5.sh [-i FASTA_FILE] [-o OUTPUT_MOTIFS_FILE] [-s]
```

## License

[MIT](LICENSE)
