# Keyness, frequency, and collocation analysis for the sexuality education journalism corpus.
# Usage:  Rscript 02_keyness_collocation.R corpus_include.csv ../outputs
# Requires: quanteda (>= 4.0), quanteda.textstats. corpus_include.csv is restricted (available from the author).
suppressMessages({library(quanteda); library(quanteda.textstats)})
a <- commandArgs(TRUE); IN <- a[1]; OUT <- if (length(a) > 1) a[2] else "."
dir.create(OUT, showWarnings = FALSE)
d <- read.csv(IN, stringsAsFactors = FALSE, encoding = "UTF-8")
corp <- corpus(d, text_field = "text", docid_field = "id")
toks <- tokens(corp, remove_punct = TRUE, remove_numbers = TRUE, remove_symbols = TRUE, remove_url = TRUE) |> tokens_tolower()
toks <- tokens_compound(toks, phrase(c("sexuality education", "sex education", "comprehensive sexuality education",
  "teenage pregnancy", "teenage pregnancies", "same sex", "same-sex", "family values", "reproductive health",
  "sexual and reproductive health", "human rights", "young people", "civil society")))
cat("tokens", sum(ntoken(toks)), "types", nfeat(dfm(toks)), "\n")
STOP <- c(stopwords("en"), "said", "also", "says", "mr", "mrs", "dr", "one", "two", "can", "will", "would", "told",
  "according", "however", "including", "news", "like", "year", "years", "new", "punch", "website", "nan",
  "punchng", "citinewsroom", "lusaka", "times", "myjoyonline", "s")
dn <- dfm_remove(dfm(toks), STOP)

# 1. Keyness: intensified vs retained regimes. LL >= 10.83 (p < .001), min. frequency 10, log ratio as effect size.
keyness <- function(x, groups, target, ref) {
  g <- dfm_group(x, groups = groups); N <- rowSums(g)
  k <- textstat_keyness(g, target = target, measure = "lr")
  k$log_ratio <- log2(((k$n_target + 0.5) / N[target]) / ((k$n_reference + 0.5) / N[ref]))
  k[abs(k$G2) >= 10.83 & (k$n_target + k$n_reference) >= 10, c("feature", "G2", "p", "log_ratio", "n_target", "n_reference")]
}
kr <- keyness(dn, docvars(dn, "regime"), "Intensified", "Retained")
kr$key_for <- ifelse(kr$G2 > 0, "Intensified", "Retained")
write.csv(kr, file.path(OUT, "keywords_regime.csv"), row.names = FALSE)
cat("regime keywords: intensified", sum(kr$G2 > 0), " retained", sum(kr$G2 < 0), "\n")

# 2. Keyness: 2021-2026 vs 2014-2020 within each regime
for (rg in c("Intensified", "Retained")) {
  sub <- dfm_subset(dn, regime == rg & period %in% c("P2 2014-2020", "P3 2021-2026"))
  kp <- keyness(sub, docvars(sub, "period"), "P3 2021-2026", "P2 2014-2020")
  kp$key_for <- ifelse(kp$G2 > 0, "2021-2026", "2014-2020")
  write.csv(kp, file.path(OUT, paste0("keywords_period_", tolower(rg), ".csv")), row.names = FALSE)
}

# 3. Top 40 frequencies per regime, normalized per 10,000 tokens
tf <- textstat_frequency(dn, groups = docvars(dn, "regime"))
tot <- tapply(ntoken(toks), docvars(toks, "regime"), sum)
tf$per10k <- tf$frequency / tot[tf$group] * 10000
write.csv(tf[tf$rank <= 40, ], file.path(OUT, "frequencies_regime.csv"), row.names = FALSE)

# 4. Collocates: symmetrical 5-word window, min. 5 co-occurrences, ranked by LogDice (Rychly, 2008)
fx <- colSums(dfm(toks))
nodes <- c("children", "parents", "girls", "family", "culture", "values", "homosexuality", "lgbtq", "western",
  "sexuality_education", "comprehensive_sexuality_education", "cse")
out <- list()
for (n in nodes) {
  kw <- kwic(toks, pattern = n, window = 5); if (nrow(kw) == 0) next
  ctx <- tokens_remove(tokens(paste(kw$pre, kw$post)), STOP)
  f <- textstat_frequency(dfm(ctx)); f <- f[f$frequency >= 5, ]
  f$logdice <- 14 + log2(2 * f$frequency / (fx[n] + fx[f$feature]))
  f$node <- n; f$node_freq <- fx[n]
  out[[n]] <- head(f[order(-f$logdice), c("node", "node_freq", "feature", "frequency", "logdice")], 10)
}
write.csv(do.call(rbind, out), file.path(OUT, "collocates_logdice.csv"), row.names = FALSE)
cat("done\n")
