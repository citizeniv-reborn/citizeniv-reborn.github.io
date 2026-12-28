# Splits a Markdown page into pieces of text, so that a translation keeps the structure and the code of the English page.
import re
def pieces(text, tr):
    """calls tr(piece) for every piece of text and returns the page with the answers put in"""
    out, code = [], False
    for line in text.split('\n'):
        if re.match(r'\s*```', line): code = not code; out.append(line); continue
        if code:  # code stays as it is, only comments and notes beside file names are translated
            m = re.match(r'(.*?(?:^|\s)-- )(.*)$', line) or re.match(r'(\s*\S+(?:/|\.\w+)\s{3,})(.*)$', line) or re.match(r'(\s*(?:\.\w+ ){2,})(.*)$', line)
            if m and re.search(r'[^\W\d_]{2}', m[2]) and not re.match(r'\w+\.\w+$', m[2]): line = m[1] + tr(m[2])
            out.append(line); continue
        if not line.strip() or re.match(r'\s*@@\w+@@\s*$', line) or re.match(r'\|[-|]+\|?$', line.strip()): out.append(line); continue
        if line.lstrip().startswith('|'):
            cells = re.split(r'(?<!\\)\|', line.strip().strip('|')); out.append('| ' + ' | '.join(one(c.strip(), tr) for c in cells) + ' |'); continue
        m = re.match(r'(\s*(?:#{2,3} |- |\d+\. )?)(.*)$', line)
        a = re.match(r'!!! (\w+) "(.*)"$', line)
        if a: out.append('!!! %s "%s"' % (a[1], one(a[2], tr))); continue
        out.append(m[1] + one(m[2], tr))
    return '\n'.join(out)
def one(s, tr):
    bare = re.sub(r'`[^`]*`|\+\+[^+]+\+\+', '', s)
    return tr(s) if re.search(r'[^\W\d_]{2}', bare) or '`-- ' in s else s
