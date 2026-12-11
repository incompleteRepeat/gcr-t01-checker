from terms import BANDS
from checker import check_hedges, check_terms, split_sentences


def test_bands_are_sane():
    for term, (bottom, top) in BANDS.items():
        assert bottom <= top


def test_hedge_is_flagged():
    assert check_hedges("Russia could expand the program.")


def test_quoted_hedge_is_skipped():
    assert check_hedges('NSA said the attack "could matter."') == []


def test_month_may_is_skipped():
    assert check_hedges("The window closes in MAY 2027.") == []


def test_good_forecast_passes():
    assert check_terms("It is likely (70%, moderate) that X happens by 2027.") == []


def test_missing_parenthetical_is_flagged():
    assert check_terms("It is likely that X happens.")[0][0] == "T01-2"


def test_confidence_in_sentence_counts():
    assert check_terms("With high confidence, X is likely (70%) by 2027.") == []


def test_missing_confidence_is_flagged():
    assert check_terms("X is likely (70%) by 2027.")[0][0] == "T01-2"


def test_out_of_band_is_flagged():
    assert check_terms("X is likely (90%, high) by 2027.")[0][0] == "T01-3"


def test_unlikely_is_not_read_as_likely():
    assert check_terms("X is unlikely (20%, moderate) by 2027.") == []


def test_sentences_split():
    assert len(split_sentences("One is here. Two is here.")) == 2


