"""Step 03 - Extract the MP's own question from the full QAG transcript, and check the author.

Problem: `textesQuestion` is empty for every QAG. The only text is `textesReponse.texte`,
the HTML of the whole exchange in the Journal officiel: a title, the chair giving the
floor, the MP's question, heckling by other MPs, stage directions such as
"(Applaudissements ...)", and the government's answer.

The rule uses the chair's own words, which follow a fixed formula in every sitting:
  1. Split the HTML into speaking turns; each turn starts with the speaker in <strong>.
  2. QUESTIONER = the person in the chair's first "La parole est à M./Mme X." sentence.
  3. QUESTION   = every turn by the questioner from that point until the chair gives the
     floor to someone else (the next "La parole est à ...", i.e. the minister) or until a
     formal government turn (speaker followed by an italic role such as "ministre").
     Heckling by other MPs and interjections by ministers are separate turns: dropped.
  4. Stage directions are removed by their wording: parenthesised text containing
     "Applaudissements", "Exclamations", "Mêmes mouvements", "les députés ... se lèvent", etc.
     Italic tags are not used, because the source often misplaces them (see clean_fragment).
  5. AUTHOR CHECK: the questioner named by the chair is compared with the author recorded
     in the dataset (acteurRef). Names are compared after removing accents, hyphens,
     spaces and case; a register surname that is longer than the transcript's
     ("Lucas-Lundy" vs "Lucas") still counts as a match.
     If there is no "La parole est à" line, we fall back to the recorded author's name.

Outputs: data/interim/qag_text.csv
    qag_uid, title, questioner_label, author_check, question_text, extraction_method, n_words
"""

import html
import re
import unicodedata
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
INTERIM = ROOT / "data" / "interim"

CHAIR = re.compile(r"^(m\.|mme)\s+(le|la)\s+pr[ée]sidente?$", re.I)
FLOOR = re.compile(r"La parole est (?:à|a)\s+(?:M\.|Mme)\s*(.+?)\s*[.,!;](?:\s|<|$)", re.I)
# the chair hands over to a government member: "... à Mme la Première ministre", "à M. le ministre ..."
GOV_TARGET = re.compile(r"^(le|la)\s+(premi[eè]re?\s+ministre|ministre|garde|secr[ée]taire|porte-parole)", re.I)
GOV_ROLE = re.compile(r"ministre|secr[ée]taire d.[ée]tat|garde des sceaux", re.I)
TITLE = re.compile(r'<p align="CENTER">\s*(.*?)\s*<a name', re.I | re.S)
STAGE = re.compile(
    r"\((?:[^()]*?)(?:Applaudissements|Exclamations|Protestations|Mêmes mouvements|Rires|Sourires|"
    r"Murmures|Huées|Brouhaha|bancs|se lèvent|applaudi|coupe le micro|mouvements|députés?\b|députées?\b|"
    r"Vifs?\b|Interruptions?|Approbations?|Rumeurs?|Silence|Huées|mouvements?\.|Tumulte|Bruit)[^()]*\)",
    re.I,
)
# directions about one person: "(M. Pierre Cordier s'exclame.)", "(L'orateur montre un document)",
# "(Mme la Première ministre hoche la tête)". Case-sensitive start, so abbreviations such as
# "(MSA)" or "(Mercosur)" are kept.
STAGE_PERSON = re.compile(r"\(\s*(?:M\.|Mme|MM\.|Mmes|L['’]orat(?:eur|rice))\s[^()]*\)")


def fold(s: str) -> str:
    """Lowercase, strip accents and every non-letter: 'Lopez-Liguori' -> 'lopezliguori'."""
    s = unicodedata.normalize("NFKD", str(s))
    s = "".join(c for c in s if not unicodedata.combining(c))
    return re.sub(r"[^a-z]", "", s.lower())


# tail of a stage direction whose opening "(Applaudissements" sat inside an <i> tag:
# "... sur les bancs du groupe LFI-NUPES.)"  (no opening parenthesis left)
STAGE_TAIL = re.compile(
    r"(?:[–-]\s*)?[^().!?]*\b(?:(?:bancs|banc)\s+(?:du|des|de\s+la|de)\s+groupes?\b|applaudi\w*\s+également)[^()]*\)"
)


def clean_fragment(s: str) -> str:
    # Italic tags are NOT used to find stage directions: in the official HTML they are often
    # misplaced (QG1778: "<i>(Mme X applaudit.)<br><br>Dimanche 7 avril ..." with </i> only
    # paragraphs later; QG458: "<i>(Mêmes mouvements.) La solution ..." ; QG898: </i> closes
    # in the middle of the direction). Stage directions are found by their wording instead.
    s = re.sub(r"<[^>]+>", " ", s)
    s = STAGE.sub(" ", s)
    s = STAGE_PERSON.sub(" ", s)
    s = STAGE_TAIL.sub(" ", s)
    return re.sub(r"\s+", " ", s).strip()


def split_turns(text: str):
    """Return [(speaker_label, raw_html_of_turn), ...]."""
    parts = re.split(r"<strong>(.*?)</strong>", text, flags=re.S)
    turns = []
    for i in range(1, len(parts) - 1, 2):
        label = re.sub(r"<[^>]+>", "", parts[i])
        label = re.sub(r"\s+", " ", label).strip(" .,:")
        turns.append((label, parts[i + 1]))
    return turns


def strip_civ(label: str) -> str:
    label = re.sub(r"^(M\.|Mme)\s*", "", label)
    label = re.sub(r"^(le|la)\s+(président|présidente|rapporteur|rapporteure)\s+", "", label, flags=re.I)
    return label.strip(" ,")


def same_person(label_a: str, label_b: str) -> bool:
    """True if two name strings refer to the same person (tolerates accents, hyphens,
    and one surname being a prefix of the other, e.g. 'Lucas' vs 'Lucas-Lundy')."""
    a, b = fold(strip_civ(label_a)), fold(strip_civ(label_b))
    if not a or not b:
        return False
    return a == b or (min(len(a), len(b)) >= 8 and (a.startswith(b) or b.startswith(a)))


def is_formal_government_turn(body: str) -> bool:
    role = re.match(r"\s*,?\s*<i>(.*?)</i>", body, flags=re.S)
    return bool(role and GOV_ROLE.search(role.group(1)))


def extract(texte_html: str, prenom: str, nom: str):
    text = html.unescape(texte_html).replace("\u00a0", " ").replace("\u202f", " ")
    title_match = TITLE.search(text)
    title = clean_fragment(title_match.group(1)) if title_match else None
    turns = split_turns(text)
    registered = f"{prenom} {nom}"

    # 1. every time the chair gives the floor: (turn index, person named)
    floors = []
    for i, (label, body) in enumerate(turns):
        if CHAIR.match(label):
            m = FLOOR.search(re.sub(r"<[^>]+>", " ", body))
            if m:
                floors.append((i, m.group(1).strip()))
    gov_floor = next((i for i, target in floors if GOV_TARGET.match(target)), len(turns))
    mp_floor = next(((i, t) for i, t in floors if i < gov_floor and not GOV_TARGET.match(t)), None)

    if mp_floor is None:
        # Non-standard opening (first question of a sitting, a farewell, ...): the chair
        # never says "La parole est à <MP>". The questioner is then the recorded author.
        start, questioner, method = 0, registered, "registered_name_fallback"
        author_check = "no_floor_line"
    else:
        start, questioner, method = mp_floor[0] + 1, strip_civ(mp_floor[1]), "chair_floor"
        author_check = "match" if same_person(questioner, registered) else "MISMATCH"

    # 2. collect the questioner's turns until the chair hands over to the government.
    #    An empty label ("<strong>. </strong>") continues the previous speaker's turn.
    pieces, speaker = [], None
    for label, body in turns[start:gov_floor]:
        speaker = speaker if not fold(label) else label
        if speaker is None or CHAIR.match(speaker):
            continue
        if is_formal_government_turn(body):
            break
        if same_person(speaker, questioner):
            pieces.append(clean_fragment(body))
    question = " ".join(p for p in pieces if p)
    return title, questioner, author_check, question, (method if question else "failed")


def main() -> None:
    qag = pd.read_csv(INTERIM / "qag_parsed.csv")
    mps = pd.read_csv(INTERIM / "mps.csv")[["acteur_ref", "prenom", "nom"]]
    df = qag.merge(mps, on="acteur_ref", how="left", validate="many_to_one")
    cols = ["title", "questioner_label", "author_check", "question_text", "extraction_method"]
    df[cols] = df.apply(lambda r: extract(r["texte_html"], r["prenom"], r["nom"]), axis=1, result_type="expand")
    df["n_words"] = df["question_text"].str.split().str.len().fillna(0).astype(int)
    df[["qag_uid"] + cols + ["n_words"]].to_csv(INTERIM / "qag_text.csv", index=False, encoding="utf-8")
    print(df["extraction_method"].value_counts().to_string(), "\n")
    print(df["author_check"].value_counts().to_string(), "\n")
    print(df["n_words"].describe().round(1).to_string())


if __name__ == "__main__":
    main()
