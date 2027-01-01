"""Article-level dictionary measures for the sexuality education journalism corpus.

Usage:  python3 01_dictionary_measures.py corpus_include.csv ../outputs/article_measures.csv

corpus_include.csv (restricted; available from the author) has columns
id, country, regime, outlet, year, period, screen, title, text, nwords.
Output: one row per article with 0/1 indicators (panic and counter-discourse elements,
actor mentions, strict actor voice) and role-indicator rates per 1,000 non-quoted words.
These are first-pass measures; panic construction, roles, stance, and justification were
coded manually (see data/ and codebook/).
"""
import csv, re, sys, collections
csv.field_size_limit(10**9)
IN, OUT = sys.argv[1], sys.argv[2]
rows = list(csv.DictReader(open(IN, encoding='utf-8')))
def rx(words):
    return re.compile(r'\b(' + '|'.join(words) + r')', re.I)

QUOTE = re.compile(r'“[^”]*”|"[^"]*"')

# --- Heteropronatalist moral panic elements (Cohen, 2002) -----------------
PANIC = {
 'Folk devils: homosexuality/LGBTQ': rx([r'homosexual', r'lgbt', r'gay\b', r'lesbian', r'same[- ]sex', r'queer', r'transgender', r'bisexual', r'sodom']),
 'Folk devils: Western/foreign agenda': rx([r'western', r'foreign', r'imported', r'un-?african', r'alien to', r'agenda', r'neo-?colonial', r'donor']),
 'Threat to children/morality': rx([r'corrupt', r'innocen', r'promiscu', r'immoral', r'pervert', r'perversion', r'satanic', r'ungodly', r'decadence', r'destroy', r'sexuali[sz]', r'moral decay', r'indecent', r'obscen']),
 'Moral entrepreneurs: religious/traditional': rx([r'church', r'bishop', r'pastor', r'clergy', r'cleric', r'imam', r'catholic', r'pentecostal', r'christian council', r'muslim', r'evangelical', r'efz', r'gpcc', r'chief\b', r'traditional leader', r'paramount']),
 'Calls for control': rx([r'\bban', r'reject', r'withdraw', r'scrap', r'suspend', r'halt', r'kick(ed|s)? against', r'oppos', r'protest', r'must not', r'should not', r'stop the']),
 'Heteropronatalist order: marriage/family/reproduction': rx([r'marriage', r'married', r'family values', r'procreat', r'virgin', r'abstinen', r'chastity', r'husband', r'\bwife', r'wives', r'motherhood', r'child-?bearing']),
}
# --- Counter-discourses ------------------------------------------------------
COUNTER = {
 'Public health: pregnancy/HIV/STIs': rx([r'teenage pregnanc', r'early pregnanc', r'unwanted pregnanc', r'unintended pregnanc', r'\bhiv', r'\bstis?\b', r'sexually transmitted', r'contracept', r'condom', r'abortion']),
 'Rights/consent/abuse prevention': rx([r'\brights?\b', r'consent', r'sexual abuse', r'\babuse', r'\brape', r'defilement', r'gender-based violence', r'\bgbv']),
}
# --- Journalistic role indicators (after Mellado et al., 2017), on non-quoted text
ROLES = {
 'Interventionist': rx([r'\bi\b', r'\bwe\b', r'\bour\b', r'\bin my view', r'\bit is high time', r'\bmust\b', r'\bshould\b']),
 'Watchdog': rx([r'fail', r'accus', r'criticis', r'criticiz', r'alleg', r'probe', r'investigat', r'scandal', r'controvers', r'condemn', r'query', r'demand(ed)? accountability']),
 'Loyal-facilitator': rx([r'commend', r'applaud', r'assur', r'committed to', r'lauded', r'hail', r'praised', r'national values', r'in line with government']),
 'Service': rx([r'\btips?\b', r'how to', r'\badvi[cs]e', r'\byou\b', r'\byour\b', r'consult a', r'experts say']),
 'Infotainment': rx([r'libido', r'orgasm', r'penis', r'vagina', r'\bin bed\b', r'sex life', r'celebrit', r'actress', r'actor', r'shock', r'romp', r'bdsm', r'erotic']),
 'Civic': rx([r'young people', r'adolescents', r'students', r'pupils', r'civil society', r'advocates?', r'campaign', r'youth', r'communit', r'citizens', r'residents', r'called on (the )?government', r'urged (the )?government']),
}
# --- Social actors: mentioned vs given voice (in a reporting clause) ---------
ACTORS = {
 'State officials': [r'minister', r'ministry', r'commissioner', r'governor', r'president', r'government', r'lawmaker', r'\bmps?\b', r'parliament', r'senator', r'ges\b', r'nerdc', r'director'],
 'Religious leaders': [r'church', r'bishop', r'pastor', r'clergy', r'cleric', r'imam', r'catholic', r'pentecostal', r'christian council', r'evangelical', r'efz', r'gpcc', r'reverend', r'\brev\b'],
 'Traditional leaders': [r'chief\b', r'chiefs\b', r'traditional leader', r'paramount', r'king\b', r'oba\b'],
 'NGOs/international agencies': [r'ngo', r'unesco', r'unfpa', r'unicef', r'foundation', r'civil society', r'\bahf\b', r'organi[sz]ation', r'initiative'],
 'Health professionals': [r'doctor', r'\bdr\b', r'nurse', r'physician', r'gynaecolog', r'gynecolog', r'health expert', r'medical'],
 'Educators': [r'teacher', r'lecturer', r'educationist', r'educator', r'principal', r'headteacher', r'professor'],
 'Parents': [r'parent', r'mother', r'father'],
 'Young people/students': [r'young people', r'student', r'pupil', r'adolescent', r'teenager', r'youth', r'learners', r'\bgirls?\b', r'\bboys?\b'],
 'LGBTQIA+ people': [r'gay\b', r'gays\b', r'lesbian', r'lgbt', r'queer', r'transgender', r'homosexuals', r'same[- ]sex'],
}
SAYING = re.compile(r'\b(said|says|told|noted|added|stated|explained|urged|argued|stressed|maintained|insisted|lamented|according to)\b', re.I)


# --- Strict voice rule: an actor counts as QUOTED only when its label occurs within 80 characters
#     before, or 40 characters after, a reporting verb in the same sentence. Mentions use ACTORS above.
ACT_STRICT = {
 'State officials':r'minister|commissioner|governor|president|lawmaker|senator|\bmps?\b|director|permanent secretary|government spokesperson|vice president',
 'Religious leaders':r'bishop|archbishop|pastor|clergy|cleric|imam|priest|reverend|\brev\b|gpcc|efz|catholic bishops|christian council|council of churches|church',
 'Traditional leaders':r'chief|traditional leader|paramount|monarch|\boba\b|king',
 'NGOs/international agencies':r'unesco|unfpa|unicef|ngo|foundation|coalition|civil society|\bahf\b|initiative|actionaid|organisation|organization',
 'Health professionals':r'doctor|\bdr\.?\b|nurse|physician|gynaecologist|gynecologist|paediatrician|consultant',
 'Educators':r'teacher|lecturer|educationist|educator|principal|headteacher|professor',
 'Parents':r'parent|mother|father|mum|dad',
 'Young people/students':r'student|pupil|adolescent|teenager|girl\b|boy\b|youth\b|learner|\d{2}-year-old|aged \d{2}',
 'LGBTQIA+ people':r'gay (man|woman|activist|person)|lesbian (woman|activist)|transgender (man|woman|person|activist)|queer (person|activist|nigerian|ghanaian)|lgbt\w* (activist|person)',
}
VERB = r'(said|says|told|noted|added|stated|explained|urged|argued|stressed|maintained|insisted|lamented|recalled|revealed)'
def spoke(sent, a):
    return re.search(r'\b(' + a + r')\b[^.]{0,80}\b' + VERB + r'\b', sent, re.I) or \
           re.search(r'\b' + VERB + r'\b[^.]{0,40}\b(' + a + r')\b', sent, re.I)

out = []
for r in rows:
    t = r['text']; nq = QUOTE.sub(' ', t)
    rec = dict(id=r['id'], regime=r['regime'], period=r['period'], country=r['country'], outlet=r['outlet'], year=r['year'])
    for k, p in {**PANIC, **COUNTER}.items():
        rec[k] = 1 if p.search(t) else 0
    elems = ['Folk devils: homosexuality/LGBTQ', 'Folk devils: Western/foreign agenda', 'Threat to children/morality',
             'Moral entrepreneurs: religious/traditional', 'Calls for control']
    fd = rec[elems[0]] or rec[elems[1]]
    rec['panic_score'] = fd + rec[elems[2]] + rec[elems[3]] + rec[elems[4]]
    rec['Moral panic (folk devil + 2 of threat/entrepreneur/control)'] = 1 if fd and (rec[elems[2]] + rec[elems[3]] + rec[elems[4]]) >= 2 else 0
    words = max(len(nq.split()), 1)
    for k, p in ROLES.items():
        hits = len(p.findall(nq))
        rec['role_' + k] = hits / words * 1000
    sents = re.split(r'(?<=[.!?”])\s+', t)
    for a, pats in ACTORS.items():
        p = rx(pats)
        rec['mention_' + a] = 1 if p.search(t) else 0
        rec['voice_' + a] = 1 if any(p.search(s) and SAYING.search(s) for s in sents) else 0
    for a, p in ACT_STRICT.items():
        rec['mention_strict_' + a] = int(bool(re.search(r'\b(' + p + r')', t, re.I)))
        rec['voice_strict_' + a] = int(any(spoke(s, p) for s in sents))
    out.append(rec)

with open(OUT, 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, fieldnames=list(out[0])); w.writeheader(); w.writerows(out)
print(len(out), 'articles written to', OUT)
