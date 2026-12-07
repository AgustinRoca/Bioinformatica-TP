from ej3 import identity, make_aligner


def align(target, query):
    return make_aligner().align(target, query)[0]


def test_identical_sequences():
    alignment = align('MKTAYIAKQR', 'MKTAYIAKQR')
    assert identity(alignment) == 100
    assert alignment.score == 5 + 5 + 5 + 4 + 7 + 4 + 4 + 5 + 5 + 5  # BLOSUM62's diagonal


def test_internal_gap_costs_ten():
    alignment = align('MKTAYIAKQR', 'MKTAIAKQR')
    assert alignment[1] == 'MKTA-IAKQR'
    assert alignment.score == 5 + 5 + 5 + 4 + 4 + 4 + 5 + 5 + 5 - 10
    assert identity(alignment) == 90


def test_end_gaps_are_free():
    alignment = align('MKTAYIAKQR', 'TAYIAK')
    assert alignment.score == 5 + 4 + 7 + 4 + 4 + 5
    assert identity(alignment) == 60
