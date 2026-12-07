#!/bin/bash
set -euo pipefail

Help()
{
   # Display Help
   echo "usage: src/ej2.sh [-h] [-i FASTA_FILE] [-o OUTPUT_BLAST_FILE] [-r] [-s]"
   echo
   echo "Ejercicio 2. FASTA -> BLAST."
   echo
   echo "optional arguments:"
   echo " -h                      show this help message and exit"
   echo " -i FASTA_FILE           Input FASTA file (default = sequences/results/protein.fasta)"
   echo " -o OUTPUT_BLAST_FILE    Output BLAST XML file (default = sequences/results/blast.out)"
   echo " -r                      Remote run. If not present, run locally"
   echo " -s                      Skip update (only relevant in local run). If not present, will check for updates of swissprot in NCBI"
}

input="sequences/results/protein.fasta"
output="sequences/results/blast.out"
remote=false
update=true
while getopts ":hsri:o:" flag
do
    case "${flag}" in
        h)
            Help
            exit 0;;
        i) input=${OPTARG};;
        o) output=${OPTARG};;
        r) remote=true;;
        s) update=false;;
        :)
            echo "Option -${OPTARG} needs an argument" >&2
            Help >&2
            exit 2;;
        *)
            echo "Unknown option -${OPTARG}" >&2
            Help >&2
            exit 2;;
    esac
done

if $remote
then
    echo "Running remote BLAST..."
    ./blast/bin/blastp -db swissprot -query "$input" -out "$output" -outfmt 5 -remote
else
    if $update
    then
        echo "Checking updates on swissprot..."
        if [ ! -x blast/bin/update_blastdb.pl ] || [ ! -d blast/data ]
        then
            echo "BLAST+ not found: install it in blast/ and create blast/data (see README)" >&2
            exit 1
        fi
        # update_blastdb.pl exits with 0 when nothing was downloaded, 1 when it downloaded files and 2 on errors
        status=0
        (cd blast/data && ../bin/update_blastdb.pl --passive --decompress swissprot) || status=$?
        if [ "$status" -gt 1 ]
        then
            echo "Updating swissprot failed" >&2
            exit "$status"
        fi
    fi
    echo "Running local BLAST..."
    ./blast/bin/blastp -db blast/data/swissprot -query "$input" -out "$output" -outfmt 5
fi
echo "Done"
