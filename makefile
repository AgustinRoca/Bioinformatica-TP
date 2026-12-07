PYTHON = python3
GEN_GB_FILE = sequences/genbank/NM_001385125.gb
PROTEIN_FASTA_FILE = sequences/results/protein.fasta
BLAST_FILE = sequences/results/blast.out
FILTERED_BLAST_FILE = sequences/results/blast_filter.xml
MSA_INPUT_FILE = sequences/fasta/msa_input.fasta
MSA_OUTPUT_FILE = sequences/results/msa_results.txt
EJ4_FASTA_DIR = sequences/results/ej4_fastas
PATTERN = "mus musculus"
MOTIFS_FILE = sequences/results/motifs.patmatmotifs
EMBOSS_FASTA_FILE = sequences/results/emboss.fasta

# `make all remote` and `make all no_update` choose the variants of exercises 2 and 5
EJ2 := $(if $(filter remote,$(MAKECMDGOALS)),ej2_remote,$(if $(filter no_update,$(MAKECMDGOALS)),ej2_local_no_update,ej2))
EJ5 := $(if $(filter no_update,$(MAKECMDGOALS)),ej5_no_update,ej5)

.PHONY: all remote no_update ej1 ej2 ej2_remote ej2_local_no_update ej3 ej4 ej5 ej5_no_update \
    clean clean_results clean_swissprot clean_prosite

all: ej1 $(EJ2) ej3 ej4 $(EJ5)

# Options of `all`, not targets of their own
remote no_update:
	@:

ej1:
	@echo "Running ej1"
	@$(PYTHON) src/ej1.py -i $(GEN_GB_FILE) -o $(PROTEIN_FASTA_FILE)

ej2:
	@echo "Running ej2 local"
	@./src/ej2.sh -i $(PROTEIN_FASTA_FILE) -o $(BLAST_FILE)

ej2_remote:
	@echo "Running ej2 remote"
	@./src/ej2.sh -i $(PROTEIN_FASTA_FILE) -o $(BLAST_FILE) -r

ej2_local_no_update:
	@echo "Running ej2 no update"
	@./src/ej2.sh -i $(PROTEIN_FASTA_FILE) -o $(BLAST_FILE) -s

ej3:
	@echo "Running ej3"
	@$(PYTHON) src/ej3.py -i $(MSA_INPUT_FILE) -o $(MSA_OUTPUT_FILE)

ej4:
	@echo "Running ej4"
	@$(PYTHON) src/ej4.py -i $(BLAST_FILE) -ob $(FILTERED_BLAST_FILE) -od $(EJ4_FASTA_DIR) -p $(PATTERN)

ej5:
	@echo "Running ej5"
	@./src/ej5.sh -i $(PROTEIN_FASTA_FILE) -o $(MOTIFS_FILE)
	@./src/ej5a.sh -i $(GEN_GB_FILE) -o $(EMBOSS_FASTA_FILE)

ej5_no_update:
	@echo "Running ej5 no update"
	@./src/ej5.sh -i $(PROTEIN_FASTA_FILE) -o $(MOTIFS_FILE) -s
	@./src/ej5a.sh -i $(GEN_GB_FILE) -o $(EMBOSS_FASTA_FILE)

clean: clean_results clean_swissprot clean_prosite

clean_results:
	@echo "Cleaning results"
	@rm -rf sequences/results/*

clean_swissprot:
	@echo "Cleaning Swissprot"
	@rm -rf blast/data/*

clean_prosite:
	@echo "Cleaning PROSITE"
	@rm -rf prosite
