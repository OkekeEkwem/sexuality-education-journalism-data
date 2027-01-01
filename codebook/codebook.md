# Codebook: Sexuality Education Journalism in Postcolonial African States

This codebook documents the corpus construction rules, automated measures, manual codes and variables in the data files.

## 1. Corpus construction

| Step | Rule |
|---|---|
| Sources | Online news about sexuality education from seven postcolonial African states that criminalize same-sex intimacy. Nigerian articles come from a keyword-matched collection screened in an earlier coding round. Articles from the other six states were collected on December 15, 2026 from each outlet's public XML sitemaps, keeping URLs whose slugs named sexuality education. Lusaka Times was also searched by full text. |
| Eligibility | Freely retrievable full text of at least 150 words (paywalled outlets could not be collected). |
| Inclusion rule | Sexuality education appears in the headline or at least twice in the body. |
| Result | 499 candidates → 401 included; 98 held for review and excluded (`data/screening_log_499.csv`). |
| Cleaning | Site boilerplate removed with pattern rules. Reader comments appended to 28 Lusaka Times articles were removed by hand: 13 in the first pass, and 15 more found during recoding on January 1, 2027 (`data/comment_cleaning_log.csv`). One pasted unrelated news item (in SEJ-ZM036) was removed with them. All reported results use the cleaned corpus. |

### Legal regime (`legal_regime`)

| Value | Countries | Definition |
|---|---|---|
| Intensified | Nigeria, Ghana, Uganda | Colonial-era anti-homosexuality law intensified by new legislation: Nigeria's Same-Sex Marriage (Prohibition) Act, 2014; Uganda's Anti-Homosexuality Act, 2023; Ghana's family values bill, passed by Parliament in 2024 and December 2026 but awaiting presidential assent. |
| Retained | Kenya, Zambia, Malawi, Zimbabwe | Colonial-era penal code retained without new legislation. |

### Period (`period`)

The periods are 2010–2013, 2014–2020 and 2021–2026, divided at legislative turning points. Two articles are undated. Because 2010–2013 holds only 14 articles, diachronic comparisons contrast 2014–2020 with 2021–2026.

## 2. Automated measures (`outputs/article_measures.csv`; `scripts/01_dictionary_measures.py`)

All dictionaries are regular expressions, matched case-insensitively. The script contains the full patterns.

### Moral panic elements (after Cohen, 2002), 0/1 per article

- **Folk devil: homosexuality/LGBTQ**: *homosexual*, *LGBT*, *gay*, *lesbian*, *same-sex*, *queer*, *transgender*, *bisexual*, *sodom*…
- **Folk devil: Western/foreign agenda**: *western*, *foreign*, *imported*, *un-African*, *alien to*, *agenda*, *neocolonial*, *donor*.
- **Threat to children/morality**: *corrupt*, *innocen(ce)*, *promiscu(ity)*, *immoral*, *pervert*, *satanic*, *ungodly*, *decadence*, *destroy*, *sexualise*…
- **Moral entrepreneurs: religious/traditional**: *church*, *bishop*, *pastor*, *clergy*, *imam*, *catholic*, *EFZ*, *GPCC*, *chief*, *traditional leader*…
- **Calls for control**: *ban*, *reject*, *withdraw*, *scrap*, *suspend*, *halt*, *kick against*, *oppose*, *protest*, *must not*…
- **Panic flag**: a folk devil (either type) plus at least two of the other three elements.

This dictionary flag marks articles for reading. It does not code panic construction, which is the manual code in §3.

### Other 0/1 indicators

- Heteropronatalist order (marriage, family, reproduction).
- Public health (pregnancy, HIV, STIs).
- Rights, consent and abuse prevention.

### Social actors

- **Mentioned (`mention_<actor>`)**: the actor's label appears anywhere in the text. This uses the broad `ACTORS` dictionaries, and it is the "mentioned" figure reported in the paper.
- **Quoted (`voice_strict_<actor>`)**: the actor's label occurs within 80 characters before, or 40 characters after, a reporting verb in the same sentence. The reporting verbs are *said, says, told, noted, added, stated, explained, urged, argued, stressed, maintained, insisted, lamented, recalled, revealed*. This uses the narrower `ACT_STRICT` dictionaries, and it is the "quoted" figure reported in the paper. Every LGBTQIA+ match was checked by hand; one false positive was removed.
- `voice_<actor>` and `mention_strict_<actor>` are looser or alternative versions, kept for transparency. They are not reported.

### Role indicators

`role_<role>` is the rate per 1,000 words of non-quoted text. These are exploratory only; the reported roles are the manual codes in §3.

## 3. Manual codes (`data/article_index_401.csv`)

All manual codes were assigned from the headline, the lead and the sourcing. Each article was read in full when needed.

### RQ1a: panic construction (`analytic_group`, `rq1a_code`, `rq1a_note`)

The 60 dictionary-flagged articles were read and assigned one `rq1a_code`:

| `rq1a_code` | n | Definition |
|---|---|---|
| Constructs panic | 40 | The article itself constructs sexuality education as a threat: it presents the folk devil and threat as credible, lets moral entrepreneurs frame the issue, and calls for or endorses control. |
| Contests panic | 8 | The article challenges the panic's claims, through an opinion writer, advocate, official or agency defending sexuality education. |
| Relays state containment | 5 | The article reports a government (or moral entrepreneurs responding to a government) defusing the panic by denying, withdrawing or reviewing the programme. |
| Incidental | 7 | The panic vocabulary appears, but the article is about another topic, such as health, safeguarding or an economic agenda. |

`rq1a_note` gives a one-line reason for each of the 20 non-constructing codes, and marks borderline cases (SEJ-GH018). Articles were recoded on January 1, 2027.

`analytic_group` combines these codes with the RQ4 sample:

| `analytic_group` | n |
|---|---|
| Panic-constructing | 40 |
| Flagged, not panic-constructing | 20 |
| Everyday (RQ4) | 331 |
| Off-topic (excluded from RQ4) | 10 (nine Ghanaian reports on India's Centre for Science and Environment, plus SEJ-ZM005) |

### RQ1b and RQ4: journalistic roles (`rq1b_roles`, `rq4_roles`)

The roles follow Mellado et al. (2017), and an article can perform more than one.

| Code | Role | Definition |
|---|---|---|
| D | Disseminator (disseminator-amplifier) | The passive pole of the interventionism dimension: relays sources' claims, press releases or motions with little or no challenge or contextualization. |
| I | Interventionist | The journalist's own voice: opinion, evaluation, proposals or calls to action. |
| W | Watchdog | Scrutinizes, questions or criticizes those in power. In panic-constructing articles this takes the form of the **heteronationalistic watchdog**, which scrutinizes the state for *permitting* sexuality education. In everyday articles it is usually oriented to young people's entitlement. |
| L | Loyal-facilitator | Supports state or national projects, or presents the government or nation positively. |
| S | Service | Advice and guidance for everyday life, such as parenting tips or how-to content. |
| C | Civic | Citizens' or civil society's perspectives, demands or mobilization, and education on rights. |
| E | Infotainment | Personalization, sensationalism, celebrity, or sex-life and entertainment framing. |

### RQ4: stance toward sexuality education (`rq4_stance`)

| Code | Stance | Definition |
|---|---|---|
| P | Supportive | Endorses school-based or comprehensive sexuality education. |
| C | Custodial | Endorses sexuality education only in custodial form: taught by parents or religious bodies, or reduced to abstinence. |
| M | Mixed or neutral | Reports without taking a side, or balances opposing positions. |
| A | Opposed | Opposes sexuality education without meeting the panic rule. |
| X | Off-topic | Excluded. |

### RQ4: primary justification (`rq4_justification`)

| Code | Justification | Definition |
|---|---|---|
| R | Protection from risk | Sexuality education as protection against pregnancy, HIV, STIs or abuse. |
| K | Knowledge, rights, or wellbeing | Sexuality education as young people's knowledge, rights, health or pleasure. |
| V | Morality and values | Sexuality education justified or rejected through morality, culture, religion or family values. |
| (blank) | None | No identifiable justification. |

## 4. Variables in the data files

| Variable | Description |
|---|---|
| `article_id` | Corpus identifier. SEJ### is Nigeria; SEJ-GH, -KE, -ZM, -UG, -MW and -ZW are Ghana, Kenya, Zambia, Uganda, Malawi and Zimbabwe. |
| `country`, `legal_regime`, `outlet` | See §1. |
| `date` | Publication date, YYYY-MM-DD. |
| `period` | See §1. |
| `headline` | Headline as published. |
| `words` | Words in the cleaned text. |
| `url` | Original URL. |
| `archived_url` | Internet Archive (Wayback Machine) snapshot. Blank means no snapshot could be made; see the README. |
| `exhibit` | Exhibit number (E1–E30) when the article is quoted in the findings. |
| `dictionary_panic_flag` | 1 if the article meets the dictionary panic rule (§2). |
| `rq1a_code`, `rq1a_note` | Reading-based code for the 60 flagged articles, with a reason (§3). |
| `analytic_group` | See §3. |
| `rq1b_roles` | Roles in panic-constructing articles. |
| `rq4_stance`, `rq4_roles`, `rq4_justification` | RQ4 codes for the 341 unflagged articles. |
| `cited_in` | Section of the findings citing the exhibit (exhibits file only). |
| `screening_decision` | Inclusion decision (screening log only). |
