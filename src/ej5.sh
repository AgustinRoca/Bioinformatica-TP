#!/bin/bash
set -euo pipefail

Help()
{
   # Display Help
   echo "usage: src/ej5.sh [-h] [-i FASTA_FILE] [-o OUTPUT_MOTIFS_FILE] [-s]"
   echo
   echo "Ejercicio 5. FASTA -> PatmatMotifs."
   echo
   echo "optional arguments:"
   echo " -h                      show this help message and exit"
   echo " -i FASTA_FILE           Input FASTA file (default = sequences/results/protein.fasta)"
   echo " -o OUTPUT_MOTIFS_FILE    Output PatmatMotifs file (default = sequences/results/motifs.patmatmotifs)"
   echo " -s                      Skip PROSITE download. If not present, will download it from expasy"
}

input="sequences/results/protein.fasta"
output="sequences/results/motifs.patmatmotifs"
download=true
while getopts ":hi:o:s" flag
do
    case "${flag}" in
        h)
            Help
            exit 0;;
        i) input=${OPTARG};;
        o) output=${OPTARG};;
        s) download=false;;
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

if $download
then
    echo "Downloading PROSITE..."
    mkdir -p prosite
    for file in prosite.dat prosite.doc
    do
        # Download to a temporary name, so a failed download doesn't replace a good file
        wget -O "prosite/$file.part" "https://ftp.expasy.org/databases/prosite/$file"
        mv "prosite/$file.part" "prosite/$file"
    done
fi
# prosextract writes its index into EMBOSS's data folder: with a system-wide EMBOSS it may need to run as root
prosextract prosite
patmatmotifs -sequence "$input" -outfile "$output"
