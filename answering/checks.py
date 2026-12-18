"""Checks on a generated answer. No LLM.

  * every sentence cites at least one source: a retrieved chunk ID, or SQL
  * every number in a sentence is in one of the sources THAT SENTENCE cites
  * SQL values may be rounded (29.4137 -> 29.41); numbers from chunks must match as written
  * SQL means the SQL result block: its values and the plan's float, cycle and year.
    The model may write the tag as "SQL" or "[SQL]"
  * no unit conversion, no change of sign

What they cannot catch: a right number attached to the wrong thing, or a false
statement without a number.
"""
import re

SQL = "SQL"
WORDS = {w: float(n) for n, w in enumerate(
    "two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen "
    "sixteen seventeen eighteen nineteen twenty".split(), start=2)}
# not preceded by a letter (SBE41, D5904100); a minus counts only when not after a digit (5-25)
NUMBER = re.compile(r"(?<![A-Za-z0-9_.])(?:(?<![\d)])[-−])?\d+(?:,\d{3})+(?:\.\d+)?"
                    r"|(?<![A-Za-z_.\d])(?:(?<![\d)])[-−])?\d+(?:\.\d+)?"
                    r"|\b(?:" + "|".join(WORDS) + r")\b", re.IGNORECASE)


def numbers(text):
    """[(value, decimals, as written)]"""
    out = []
    for m in NUMBER.finditer(text):
        raw = m[0]
        if raw.lower() in WORDS:
            out.append((WORDS[raw.lower()], 0, raw))
            continue
        plain = raw.replace(",", "").replace("−", "-")
        out.append((float(plain), len(plain.partition(".")[2]), raw))
    return out


def _in_chunk(value, source):
    return any(abs(value - s) < 1e-9 for s, _, _ in source)


def _in_sql(value, decimals, source):
    return any(abs(value - s) < 1e-9 or abs(value - round(s, decimals)) < 1e-9 for s, _, _ in source)


def check(sentences, chunks, sql_text):
    """sentences: [(text, [cited ids])]; chunks: {retrieved id: text}; sql_text: the SQL block
    or None. Returns a list of problems; empty means the answer passed."""
    problems = [] if sentences else ["the answer is empty"]
    sql = numbers(sql_text) if sql_text else None
    for i, (text, cites) in enumerate(sentences, start=1):
        cites = [SQL if c.strip() == "[SQL]" else c for c in cites]   # the model writes the tag as shown
        if not cites:
            problems.append(f"sentence {i} cites nothing")
        for cite in cites:
            if cite == SQL and sql is None:
                problems.append(f"sentence {i} cites SQL, but there is no SQL result")
            elif cite != SQL and cite not in chunks:
                problems.append(f"sentence {i} cites {cite}, which was not retrieved")
        for cid in chunks:                   # an ID written in the text is not a claim
            text = text.replace(cid, " ")
        cited = [numbers(chunks[c]) for c in cites if c in chunks]
        for value, decimals, raw in numbers(text):
            if SQL in cites and sql is not None and _in_sql(value, decimals, sql):
                continue
            if any(_in_chunk(value, source) for source in cited):
                continue
            problems.append(f"sentence {i}: {raw} is not in a source it cites")
    return problems
