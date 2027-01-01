# Data and Code: Sexuality Education Journalism in Postcolonial African States

This repository holds the replication materials for a corpus-based critical discourse analysis. The corpus is 401 online news articles about sexuality education, published 2010–2026 in seven African states that criminalize same-sex intimacy.

**Browse the dataset online:** https://okekeekwem.github.io/sexuality-education-journalism-data/

## What is here

| Folder / file | Contents |
|---|---|
| `data/article_index_401.csv` | One row per article, no text. Columns: metadata, original URL, Internet Archive URL, exhibit number, dictionary panic flag, analytic group and all manual codes (RQ1a panic code with a one-line reason; RQ1b roles; RQ4 stance, roles and justification). |
| `data/exhibits_index_30.csv` | The 30 articles quoted in the findings (E1–E30), with original and archived URLs and the section that cites each one. |
| `data/screening_log_499.csv` | All 499 candidate articles, with the inclusion decision for each. |
| `data/comment_cleaning_log.csv` | The 15 Lusaka Times articles from which leftover reader comments were removed in the second cleaning pass, with word counts before and after. |
| `data/SEJ_dataset_index.xlsx` | The three tables above in one workbook. |
| `index.html` | The browsable page above (searchable exhibits and article index). It also works offline: download the repository, unzip it, and open `index.html` in a browser. |
| `data_availability_statement.txt` | Suggested statement for the manuscript. |
| `codebook/codebook.md` | Inclusion rules, regime and period definitions, dictionary measures, manual coding categories, and every variable. |
| `scripts/01_dictionary_measures.py` | Article-level dictionary measures: panic elements, actor mentions and the strict voice rule. Python 3, standard library only. |
| `scripts/02_keyness_collocation.R` | Keyness (LL ≥ 10.83, minimum frequency 10, log ratio), frequencies per 10,000 tokens, and LogDice collocates (5-word window, minimum 5). Requires R with quanteda and quanteda.textstats. |
| `outputs/` | The results both scripts produce from the full corpus: `article_measures.csv` (no text), `keywords_regime.csv`, `keywords_period_intensified.csv`, `keywords_period_retained.csv`, `frequencies_regime.csv` and `collocates_logdice.csv`. |

## What is not here, and why

The full texts of the news articles are copyrighted by their publishers and are **not redistributed**. Readers can get them in three ways:

1. **Archived copies.** Each article's `archived_url` links to an Internet Archive snapshot. A blank `archived_url` means the archive could not capture that page (some outlets block automated capture); the original `url` is given in every case.
2. **Original URLs.** Links may change or break over time.
3. **On request.** The cleaned full-text corpus (`corpus_include.csv`, the input both scripts read) is available from the author to researchers for non-commercial research.

## Reproducing the results

```
python3 scripts/01_dictionary_measures.py corpus_include.csv outputs/article_measures.csv
Rscript scripts/02_keyness_collocation.R corpus_include.csv outputs
```

With the corpus file, these commands regenerate every file in `outputs/`.

Without the corpus file, everything reported in the paper about stance, roles, justification and panic construction can still be computed from `data/article_index_401.csv`. Actor mention and voice figures can be computed from `outputs/article_measures.csv`. For example, NGOs are quoted in 26.0% of supportive everyday articles: take the mean of `voice_strict_NGOs/international agencies` over rows where `rq4_stance` = Supportive.

## Identifiers

The identifier prefix shows the country:

| Prefix | Country | Articles |
|---|---|---|
| SEJ### | Nigeria | 221 |
| SEJ-GH | Ghana | 88 |
| SEJ-ZM | Zambia | 50 |
| SEJ-KE | Kenya | 30 |
| SEJ-MW | Malawi | 5 |
| SEJ-UG | Uganda | 4 |
| SEJ-ZW | Zimbabwe | 3 |

All Zambian articles are from Lusaka Times.

## License

The data files, codebook and outputs are released under CC BY 4.0 (`LICENSE-DATA.md`), and the scripts under the MIT License (`LICENSE`). To cite, see `CITATION.cff`. Article metadata (headlines, dates, URLs) is factual bibliographic information. No article text is included beyond the headlines.
