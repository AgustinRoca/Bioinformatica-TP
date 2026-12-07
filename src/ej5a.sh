#!/bin/bash
set -euo pipefail

Help()
{
   # Display Help
   echo "usage: src/ej5a.sh [-h] [-i GENBANK_FILE] [-o OUTPUT_FASTA_FILE]"
   echo
   echo "Ejercicio 5a. Nucleotide GenBank -> Protein FASTA."
   echo
   echo "optional arguments:"
   echo " -h                      show this help message and exit"
   echo " -i GENBANK_FILE         Input GenBank file (default = sequences/genbank/NM_001385125.gb)"
   echo " -o OUTPUT_FASTA_FILE    Output FASTA file (default = sequences/results/emboss.fasta)"
}

input="sequences/genbank/NM_001385125.gb"
output="sequences/results/emboss.fasta"
while getopts ":hi:o:" flag
do
    case "${flag}" in
        h)
            Help
            exit 0;;
        i) input=${OPTARG};;
        o) output=${OPTARG};;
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

getorf -sequence "$input" -outseq "$output"
