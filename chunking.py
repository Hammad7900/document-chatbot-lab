import re

def _split_long(sentence, size):
    """Bohat lambi line (bina full stop) ko words par tor deta hai."""
    out, cur = [], ""
    for w in sentence.split():
        if cur and len(cur) + len(w) + 1 > size:
            out.append(cur)
            cur = w
        else:
            cur = (cur + " " + w).strip()
    if cur:
        out.append(cur)
    return out


def chunk_text(text, chunk_size=600, overlap=1):
    """Section-aware chunking:
    1. Numbered headings (1., 2., ...) se sections bante hain.
    2. Har section ke sentences chunk_size tak pack hote hain.
    3. Overlap sentences agle chunk mein dohraye jate hain (context na toote).
    4. Har chunk ke start mein section heading hoti hai."""
    sections, head, buf = [], "", []
    for line in text.replace("\r", "").split("\n"):
        line = line.strip()
        if not line:
            continue
        if re.match(r"^\d+\.\s", line):
            if head or buf:
                sections.append((head, buf))
            head, buf = line, []
        else:
            for s in re.split(r"(?<=[.!?۔])\s+", line):
                s = s.strip()
                if not s:
                    continue
                buf.extend(_split_long(s, chunk_size) if len(s) > chunk_size else [s])
    if head or buf:
        sections.append((head, buf))

    chunks = []
    for head, sents in sections:
        prefix = (head + "\n") if head else ""
        if not sents:
            chunks.append(head)
            continue
        cur, new = [], 0
        for s in sents:
            if cur and len(" ".join(cur)) + len(s) > chunk_size:
                chunks.append(prefix + " ".join(cur))
                cur = cur[-overlap:] if overlap > 0 else []
                new = 0
            cur.append(s)
            new += 1
        if new > 0:
            chunks.append(prefix + " ".join(cur))
    return [c for c in chunks if c.strip()]



if __name__ == "__main__":
    print(chunk_text("1. Delivery\nWeekday delivery only.\n2. Returns\nKeep your receipt."))
