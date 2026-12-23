# Analysis scripts

Run from this folder. The first argument is a local clone of the experiment repository, the second is the output folder.

    python lodo.py <repository> .          # six- and ten-dataset LODO, about 7 minutes on two cores -> lodo_long.csv
    python build_tables.py <repository> .  # writes the data tables to ../tables and all numbers to facts.txt
    python verify.py <repository> .        # recomputes the numbers quoted in the text -> checks.md

Needs Python 3.10 or later with numpy, pandas, scipy and scikit-learn.

## confirm/ : confirmation test on MUStARD, SEMAINE, IEMOCAP and MELD

`PROTOCOL.md` and `PROTOCOL_ADDENDUM.md` hold the criteria, `FROZEN_SHA256.txt` the hashes stored before any gain was read.

    python features.py <public files> <features>        # text encoders, released audio and video vectors
    python episodes.py <features> <episodes> <dataset>  # episode grid
    python wordloss.py <public files> <features> <words>
    python forecast.py <repository> episodes_new.csv    # C1-C4 -> confirm_results.csv, confirm_summary.txt
    python score_words.py <repository> <words>          # C5 -> words_mae.csv, words_summary.txt
    python make_table.py                                # -> ../../tables/tab_confirm.tex

`score_words.py` and `make_table.py` were written after the freeze; they only score and format. The IEMOCAP part of the word-loss run
was interrupted and completed later with the unchanged script. Needs torch and spaCy (en_core_web_trf and en_core_web_md 3.8.0).
