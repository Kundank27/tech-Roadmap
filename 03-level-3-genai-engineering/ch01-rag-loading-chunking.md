# ✂️ L3-CH01: RAG 1: Loading aur Chunking

> ⏱️ **Time:** 4 din (2 ghante/din) · 🏅 **Badge:** ✂️ Chunk Chef · ⭐ **XP:** 4 × 20 + 100 = 180
> 🎯 **Is chapter ke baad tum kar paoge:** PDF/HTML/DOCX/table/scanned documents ko load karke saaf karna, sahi metadata lagana, aur 5 alag chunking strategies (fixed, recursive, sentence, semantic, markdown-aware) khud Python me likh ke compare karna.
> 📌 **Pehle ye aana chahiye:** [L2-CH14: Embeddings aur Semantic Search](../02-level-2-ml-early-genai/ch14-embeddings-semantic-search.md), [L2-CH16: Boss Project: PDF Q&A Bot (Simple RAG)](../02-level-2-ml-early-genai/ch16-boss-pdf-qa-bot-simple-rag.md), [L2-CH17: Level 2 Boss Checkpoint](../02-level-2-ml-early-genai/ch17-level-2-boss-checkpoint.md)

---

## 🎬 Kahani: Open-book exam aur ek bikhri hui library

Socho board exam hai, lekin **open-book**. 📖 Tumhe saari kitaabein le jaane ki permission hai. Kya tum top karoge?

Sirf tab, jab:
1. Kitaabein **sahi** hon (Physics ke paper me Cooking ki kitaab kis kaam ki? 😅)
2. Har chapter pe **sticky notes / index** lage hon, taaki 10 second me sahi page mil jaaye
3. Tum poori kitaab copy na karo, sirf **sahi paragraph** utha ke answer likho

LLM ke saath bhi yahi hai. LLM ne company ki HR policy, tumhare bank ke rules ya kal ka circular kabhi padha hi nahi. Usse sahi answer chahiye to use exam hall me **sahi paragraph** dena padega. Isko kehte hain **RAG (Retrieval-Augmented Generation)**.

Level 2 me tumne ek simple PDF bot banaya tha. Lekin MNC me documents 50,000 hote hain: scanned PDFs, Excel tables, Confluence pages, Word files, sab bikhre hue. 😵 Agar loading aur chunking kharab hai, to baaki pipeline kitni bhi fancy ho, answer kachra aayega. **Garbage in, garbage out.**

Is chapter me hum RAG ki neev (foundation) banayenge: **documents ko load karna, saaf karna, label lagana, aur sahi size ke tukdon me kaatna.** ✂️

---

## 📅 Day 1: RAG kya hai, kab chahiye, aur poora pipeline

### 📖 Samjho

**LLM ki 3 badi problems:**
1. **Knowledge cutoff:** model ne ek date tak ka data padha. Uske baad ki cheezein (naya circular, aaj ka stock) use nahi pata.
2. **Private data:** tumhari company ki internal policy internet pe thi hi nahi, to model ne kabhi dekhi nahi.
3. **Hallucination:** jab model ko nahi pata, wo kabhi-kabhi confident hoke galat jawab bana deta hai.

Inhe solve karne ke **3 tareeke** hain. Exam analogy se samjho:

| Tareeka | Exam analogy | Kya hota hai | Kab use karo |
|---|---|---|---|
| **RAG** | Open-book exam 📖 | Har sawal pe relevant paragraphs dhoondh ke prompt me daal do | Knowledge baar-baar badalta hai, citations chahiye, data private hai |
| **Fine-tuning** | Coaching class me ratta 🧠 | Model ke weights ko tumhare data pe aur train karo | Style/format/tone sikhana, specific task me consistent behaviour (Chapter 9) |
| **Long context** | Poori library exam hall me le jao 📚 | Saare documents seedha prompt me daal do | Documents kam hain (kuch sau pages), ek-baar ka analysis |

**Important baat:** Fine-tuning **naye facts** sikhane ka achha tareeka nahi hai. Facts badalte hain (leave policy har saal badalti hai), aur har baar retrain mehenga hai. Fine-tuning **behaviour** sikhata hai, RAG **knowledge** deta hai. Interview me ye line bahut kaam aayegi. 😉

**Long context kyun kaafi nahi?** Aajkal models bahut lambe context (laakhon tokens) le sakte hain, lekin:
- 💸 **Cost:** har sawal pe 5 lakh tokens bhejoge to bill dekh ke CFO behosh. (Prompt caching se kam hota hai, lekin zero nahi.)
- 🐢 **Latency:** zyada tokens = zyada time.
- 🎯 **Focus:** bahut lamba context me model kabhi-kabhi beech ki cheez miss kar sakta hai ("lost in the middle" naam se research hai, search karein).
- 🔐 **Access control:** HR ka salary data har employee ke prompt me nahi ja sakta. RAG me hum filter laga sakte hain.
- 📚 **Scale:** 50,000 documents kisi bhi context window me fit nahi honge.

Real duniya me aksar **combination** chalta hai: RAG se top 10-20 chunks lao, unhe ek lambe context me daalo.

### 🗺️ RAG ka poora pipeline

RAG ke **do phase** hote hain:

```
=================  PHASE 1: INDEXING (offline, ek baar / roz raat)  =================

 📄 PDF   🌐 HTML   📝 DOCX   📊 Excel   🖼️ Scanned
     \       |        |        |        /
      ▼      ▼        ▼        ▼       ▼
   ┌──────────┐   ┌──────────┐   ┌──────────────┐   ┌───────────┐   ┌──────────────┐
   │  LOAD    │──▶│  CLEAN   │──▶│ CHUNK +      │──▶│  EMBED    │──▶│ VECTOR DB    │
   │ (loader) │   │(headers, │   │ METADATA     │   │(text →    │   │ (store +     │
   │          │   │ noise)   │   │(source,page) │   │ vector)   │   │  index)      │
   └──────────┘   └──────────┘   └──────────────┘   └───────────┘   └──────────────┘
      ▲ CH01         ▲ CH01          ▲ CH01           ▲ L2-CH14         ▲ CH02

=================  PHASE 2: QUERY (online, har sawal pe)  ==========================

 🙋 User ka sawal
      │
      ▼
 ┌──────────┐   ┌───────────┐   ┌──────────┐   ┌──────────────┐   ┌──────────────┐
 │ (rewrite)│──▶│  EMBED    │──▶│ RETRIEVE │──▶│ RERANK +     │──▶│ LLM GENERATE │──▶ Answer + [citations]
 │  query   │   │  query    │   │  top-k   │   │ ASSEMBLE     │   │ (Claude)     │
 └──────────┘   └───────────┘   └──────────┘   └──────────────┘   └──────────────┘
                                   ▲ CH02          ▲ CH03              ▲ CH03
```

Is chapter me hum **Phase 1 ke pehle teen dabbe** (Load, Clean, Chunk + Metadata) master karenge. Agle chapter me vector DB, uske baad retrieval aur citations.

**Ek chhoti terminology list:**
- **Document:** ek source file (ek PDF, ek web page).
- **Chunk:** document ka chhota tukda (jaise 300-800 tokens), jo retrieve hota hai.
- **Metadata:** chunk ke saath chipka label: kahan se aaya, kaun sa page, kis date ka, kaun dekh sakta hai.
- **Corpus:** saare documents ka collection.
- **Grounding:** answer ko diye gaye context pe tika ke rakhna (apni taraf se kahaani nahi).

### 💻 Code karo

Pehle bina kisi library ke ek **toy RAG** banao, taaki idea dimaag me baith jaaye. Retrieval yahan simple "kitne common words" se hai (real me embeddings, L2-CH14 wala).

`projects/l3ch01/toy_rag.py`:

```python
# 📚 Toy RAG: "open-book exam" bina kisi library ke
import re

documents = {
    "hr_leave.txt": "Har employee ko saal me 24 paid leaves milti hain. Sick leave ke liye doctor certificate chahiye.",
    "it_laptop.txt": "Naya laptop IT helpdesk portal se request karo. Approval ke baad 3 working days me milta hai.",
    "travel.txt": "Domestic travel me economy class allowed hai. Hotel ka limit 4000 rupaye per night hai.",
}

def words(text):
    return set(re.findall(r"\w+", text.lower()))

def retrieve(question, k=1):
    q = words(question)
    scored = [(len(q & words(text)), name) for name, text in documents.items()]
    scored.sort(reverse=True)
    return [name for score, name in scored[:k] if score > 0]

def build_prompt(question):
    hits = retrieve(question)
    context = "\n".join(f"[{h}] {documents[h]}" for h in hits)
    return f"Sirf neeche diye context se jawab do.\n\nContext:\n{context}\n\nSawal: {question}"

print(build_prompt("Hotel ka limit kitna hai travel me?"))
```

**Output:**
```
Sirf neeche diye context se jawab do.

Context:
[travel.txt] Domestic travel me economy class allowed hai. Hotel ka limit 4000 rupaye per night hai.

Sawal: Hotel ka limit kitna hai travel me?
```

Ye prompt ab Claude ko bhejo (L2-CH13 wala code):

```python
import os
import anthropic

client = anthropic.Anthropic()  # pehle `ant auth login` (browser sign-in), ya ANTHROPIC_API_KEY env var
MODEL = os.getenv("LLM_MODEL", "claude-opus-5-5")  # practice ke liye sasta model jaise claude-haiku-5-5 bhi le sakte ho (pricing check karo)

resp = client.messages.create(
    model=MODEL,
    max_tokens=16000,
    system="Tum company ke HR assistant ho. Context ke bahar ka jawab mat do.",
    messages=[{"role": "user", "content": build_prompt("Hotel ka limit kitna hai travel me?")}],
)
if resp.stop_reason == "end_turn":
    for b in resp.content:
        if b.type == "text":
            print(b.text)
```

`[travel.txt]` jaisa label dekha? Wahi aage chal ke **citation** banega. 🔖

### 🧪 Khud karo (Mission)

- [ ] `documents` me 2 aur files jodo (canteen timing, WFH policy) aur 3 alag sawal pucho. Kaunsa galat retrieve hua aur kyun?
- [ ] Sawal "Mujhe chhutti kitni milti hai?" pucho. Retrieval fail hoga (word "leave" vs "chhutti"). Ye **vocabulary mismatch** hai, isi liye embeddings chahiye. Ek line me likho kyun.
- [ ] Apne words me ek table banao: tumhare college/office ke 3 use cases, har ek ke liye RAG / fine-tuning / long context me se kya choose karoge aur kyun.
- [ ] 🌶️ `retrieve` me stopwords ("hai", "me", "ka", "ki") hata ke dekho. Results better hue?

> 💡 **Pro tip:** Interview me "RAG vs fine-tuning" pucha jaye to bolo: *"RAG for knowledge, fine-tuning for behaviour; aksar dono saath."* Phir ek example do. Interviewer khush. 😎

✅ **Day 1 done?** → `python tracker/progress.py log L3-CH01 1 "RAG vs fine-tuning vs long context, pipeline overview"` 🔥

---

## 📅 Day 2: Loaders, Cleaning aur Metadata (kachra andar, kachra bahar)

### 📖 Samjho

**Loader** = wo code jo kisi file format se **plain text + structure** nikaalta hai. Har format ki apni nautanki hai:

| Format | Problem | Popular Python tool | Tip |
|---|---|---|---|
| **PDF (digital)** | Text hai, lekin columns, headers, footers, page numbers mix ho jaate hain | `pypdf`, `pdfplumber`, `PyMuPDF` (`pymupdf`) | Page number metadata me rakho |
| **PDF (scanned)** | Text nahi, sirf image hai! | OCR: `pytesseract` (Tesseract), cloud OCR (AWS Textract, Azure Document Intelligence, Google Document AI) | Pehle check karo: text extract hua ya khaali aaya? |
| **HTML** | Menu, ads, footer, scripts ka kachra | `BeautifulSoup` (`bs4`), stdlib `html.parser`, `trafilatura` | `<nav>`, `<footer>`, `<script>` hatao |
| **DOCX** | Headings ki styles, tables | `python-docx` | Heading style se sections pakdo |
| **Tables (PDF/Excel)** | Row-column ka matlab text me khatam ho jaata hai | `pdfplumber` (tables), `pandas.read_excel` | Har row ko "Column: value" sentence me badlo, ya Markdown table rakho |
| **Mixed (sab kuch)** | Har format alag code | `unstructured`, `docling` (verify karein), LlamaIndex/LangChain loaders | Prototyping ke liye achhe; production me output check karo |

**Scanned PDF ka trap 🪤:** `pypdf` scanned PDF pe khaali string `""` deta hai, error nahi. Tumhara bot chupchaap kuch index hi nahi karega! Isliye rule: **agar ek page ka text 20-30 characters se kam hai, us page ko OCR me bhejo.**

**Tables ka trap:** Ye table:

| Grade | Hotel limit |
|---|---|
| L1-L3 | ₹3000 |
| L4+ | ₹6000 |

PDF se plain text me aisa aata hai: `Grade Hotel limit L1-L3 ₹3000 L4+ ₹6000`. Ab model confuse. Better: har row ko ek sentence banao: `"Grade L1-L3: Hotel limit ₹3000."` Isse **row-to-text** (ya table linearization) kehte hain.

**Cleaning** = noise hatana jo retrieval kharab karta hai:
- Har page pe repeat hone wale header/footer ("CONFIDENTIAL", "Page 3 of 10")
- Line ke end pe tooti hui hyphenation ("poli-\ncy" → "policy")
- Extra spaces, 5-5 blank lines, non-breaking space (` `), ajeeb unicode
- Boilerplate (cookie banners, "Share on WhatsApp" buttons)

⚠️ **Over-cleaning bhi galat hai.** Numbers, `₹`, `%`, dates, section numbers ("Clause 4.2") mat udao. Wahi to log poochte hain!

**Metadata** = har chunk pe chipka "address label" 🏷️. Ye sabse underrated cheez hai. Production me ye fields lagbhag hamesha chahiye:

| Field | Example | Kyun zaroori |
|---|---|---|
| `source` | `hr/leave_policy_2026.pdf` | Citation dikhane ke liye |
| `page` | `4` | User seedha page khol sake |
| `section` | `Leave Policy > Sick Leave` | Context + citation |
| `date` / `version` | `2026-04-01` | Purani policy vs nayi: latest ko prefer karo |
| `access_group` | `["hr", "all_employees"]` | **Security:** sirf allowed log hi ye chunk dekhein |
| `doc_type`, `language`, `department` | `policy`, `en`, `finance` | Filtering ("sirf finance docs me dhoondo") |
| `chunk_id` | `leave_policy_2026#p4#c2` | Update/delete aur citation ke liye unique ID |

`access_group` ke bina RAG ek **data leak machine** hai: intern pooche "CEO ki salary kitni hai?" aur bot board minutes se padh ke bata de. 😱 Filter retrieval ke **time pe** lagta hai (Chapter 2 me dekhenge), aur uske liye metadata **load ke time** pe lagana padta hai.

### 💻 Code karo

Pehle ek stdlib-only HTML loader + cleaner (ye bina install ke chalega). `projects/l3ch01/loaders.py`:

```python
import re
from dataclasses import dataclass, field
from html.parser import HTMLParser

@dataclass
class Document:
    text: str
    metadata: dict = field(default_factory=dict)

class TextExtractor(HTMLParser):
    """HTML se sirf visible text nikalo; script/style/nav/footer skip."""
    SKIP = {"script", "style", "nav", "footer"}
    def __init__(self):
        super().__init__()
        self.parts, self.skip_depth = [], 0
    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.skip_depth += 1
    def handle_endtag(self, tag):
        if tag in self.SKIP and self.skip_depth:
            self.skip_depth -= 1
    def handle_data(self, data):
        if not self.skip_depth and data.strip():
            self.parts.append(data.strip())

def load_html(html, source):
    p = TextExtractor()
    p.feed(html)
    return Document("\n".join(p.parts), {"source": source, "type": "html"})

def clean_text(text):
    text = text.replace(" ", " ")                       # non-breaking space
    text = re.sub(r"(\w)-\n(\w)", r"\1\2", text)              # "poli-\ncy" -> "policy"
    text = re.sub(r"Page \d+ of \d+", "", text)               # page footer hatao
    text = re.sub(r"CONFIDENTIAL - ACME CORP", "", text)      # repeat header hatao
    text = re.sub(r"[ \t]+", " ", text)                       # extra spaces
    text = re.sub(r"\n{3,}", "\n\n", text)                    # 3+ newlines -> 2
    return text.strip()

html = """<html><head><style>.x{color:red}</style></head><body>
<nav>Home | About | Login</nav>
<h1>Refund Policy</h1><p>Order cancel karne pe refund 5-7 din me aata hai.</p>
<script>trackUser()</script><footer>© 2026 Acme</footer></body></html>"""
doc = load_html(html, "refund.html")
print(doc)

raw = "CONFIDENTIAL - ACME CORP\nLeave poli-\ncy ke   hisaab se 24 leaves.\n\n\n\nPage 3 of 10"
print(repr(clean_text(raw)))
```

**Output:**
```
Document(text='Refund Policy\nOrder cancel karne pe refund 5-7 din me aata hai.', metadata={'source': 'refund.html', 'type': 'html'})
'Leave policy ke hisaab se 24 leaves.'
```

Nav, script aur footer gayab, hyphen joda gaya, header-footer saaf. 🧹

Ab real files ke liye (ye libraries install karni padengi: `pip install pypdf python-docx pdfplumber`). ⚠️ Library APIs badal sakti hain, official docs verify karein.

```python
from pypdf import PdfReader
import docx          # pip install python-docx
import pdfplumber

def load_pdf(path, access_group):
    """Har page ek Document, page number metadata me."""
    docs = []
    for i, page in enumerate(PdfReader(path).pages, start=1):
        text = page.extract_text() or ""
        if len(text.strip()) < 25:
            print(f"⚠️ {path} page {i}: text nahi mila, shayad scanned hai -> OCR queue me daalo")
            continue
        docs.append(Document(clean_text(text), {
            "source": path, "page": i, "type": "pdf", "access_group": access_group,
        }))
    return docs

def load_docx(path):
    """Heading styles se section track karo."""
    d, section, docs = docx.Document(path), "Intro", []
    for para in d.paragraphs:
        if para.style.name.startswith("Heading"):
            section = para.text.strip()
        elif para.text.strip():
            docs.append(Document(para.text.strip(), {"source": path, "section": section}))
    return docs

def pdf_tables_as_sentences(path):
    """Table ki har row ko 'Header: value' sentence me badlo."""
    rows_text = []
    with pdfplumber.open(path) as pdf:
        for page_no, page in enumerate(pdf.pages, start=1):
            for table in page.extract_tables():
                header, *rows = table
                for row in rows:
                    pairs = [f"{h}: {v}" for h, v in zip(header, row) if v]
                    rows_text.append(Document("; ".join(pairs) + ".", {"source": path, "page": page_no, "type": "table_row"}))
    return rows_text
```

**Scanned PDF ke liye OCR** (Tesseract alag se install karna padta hai, aur `pdf2image` ko Poppler chahiye; verify karein):

```python
# pip install pytesseract pdf2image
from pdf2image import convert_from_path
import pytesseract

def ocr_pdf(path):
    pages = convert_from_path(path, dpi=300)          # har page ek image
    return [Document(clean_text(pytesseract.image_to_string(img)), {"source": path, "page": i, "ocr": True})
            for i, img in enumerate(pages, start=1)]
```

`"ocr": True` metadata me rakhna achhi aadat hai: OCR text me galtiyan hoti hain ("0" vs "O", "1" vs "l"), baad me debugging aasaan hoti hai.

### 🧪 Khud karo (Mission)

- [ ] Kisi bhi Wikipedia page ka HTML save karo (`Ctrl+S`) aur `load_html` chalao. Kitna kachra bacha? `SKIP` me `aside`, `header` bhi jodo.
- [ ] `clean_text` me ek rule jodo jo email addresses ko `[EMAIL]` se replace kare (privacy ke liye, regex: `r"\S+@\S+\.\w+"`).
- [ ] Ek PDF lo (koi bhi sarkari circular), `load_pdf` chalao, aur har page ka `len(text)` print karo. Koi page suspicious lagta hai?
- [ ] 🌶️ Ek CSV/Excel file ko `pandas` se padho aur har row ko `"Column: value; Column: value."` sentence me badlo. 5 rows print karo.

> 💡 **Pro tip:** Production me loader ke baad hamesha **5-10 random documents ka text aankh se padho.** 80% RAG bugs yahin pakde jaate hain: khaali page, ulte columns, tooti table. Koi fancy metric is "aankh se check" ko replace nahi karta. 👀

✅ **Day 2 done?** → `python tracker/progress.py log L3-CH01 2 "loaders, cleaning, metadata"` 🔥

---

## 📅 Day 3: Chunking 1: Fixed, Recursive, Sentence + Overlap

### 📖 Samjho

**Chunking kyun?** Teen wajah:
1. **Embedding model ki limit:** zyada tar embedding models ek limit tak hi tokens padhte hain (jaise `all-MiniLM-L6-v2` lagbhag 256 word-pieces tak; aage ka text kaat deta hai, verify karein). Poora 40 page ka PDF ek vector me nahi jaata.
2. **Precision:** ek vector agar poore document ka "average" matlab rakhe, to specific sawal ("sick leave me certificate kab chahiye?") se match kamzor hoga. Chhota focused chunk = sharp match. 🎯
3. **Prompt budget:** LLM ko sirf relevant tukde bhejne hain, poori kitaab nahi.

Analogy: **Pizza slicing** 🍕. Bahut bade slice: haath me nahi aata (embedding blur, prompt mehenga). Bahut chhote slice: topping (context) gir jaati hai, ek bite me kuch samajh nahi aata. Sahi size = maza.

**Strategy 1: Fixed-size chunking**
- Har N characters (ya tokens) pe kaato. Bas.
- ✅ Simple, fast, predictable size.
- ❌ Sentence ya word ke beech me kaat deta hai: "Sick leave ke liye doc" | "tor certificate chahiye". 😬

**Strategy 2: Recursive character splitting** (LangChain ka `RecursiveCharacterTextSplitter` isi idea pe hai)
- Separators ki priority list: pehle `"\n\n"` (paragraph), phir `"\n"` (line), phir `". "` (sentence), phir `" "` (word).
- Pehle bade separator se todo. Koi tukda ab bhi bada hai? Use agle chhote separator se todo. Chhote tukde jo saath me fit ho sakte hain, unhe jodo.
- ✅ Natural boundaries respect karta hai, size bhi control me. **Most common default.**

**Strategy 3: Sentence-based**
- Text ko sentences me todo (regex ya `nltk`/`spaCy`), phir N sentences ka ek chunk.
- ✅ Kabhi sentence nahi tootta. ❌ Sentence lengths alag-alag, to chunk size unpredictable. Hindi/Hinglish me "।" jaise punctuation pe regex dhyan se likho.

**Overlap kya hai?** Agle chunk ki shuruaat me pichle chunk ka thoda hissa repeat karo. Jaise TV serial me "pichle episode me aapne dekha..." 📺. Agar important baat boundary pe toot gayi, to bhi kisi ek chunk me poori mil jaayegi.

```
Text:     [==========A==========][==========B==========][==========C==========]
Overlap:  [=====chunk 1=====]
                       [=====chunk 2=====]          (chunk 2 me chunk 1 ka end repeat)
                                      [=====chunk 3=====]
```

Typical overlap: chunk size ka **10-20%**. Zyada overlap = zyada duplicate chunks = zyada storage aur retrieval me same cheez baar-baar.

**Characters vs tokens:** LLMs aur embedding models **tokens** me sochte hain. Rough English rule: 1 token ≈ 4 characters ≈ 0.75 words. Hinglish/Hindi me tokens zyada bante hain. Production me size tokens me naapo (jaise `tiktoken` ya model ka apna tokenizer, ya Claude ke liye token counting API); seekhne ke liye characters theek hain.

### 💻 Code karo

`projects/l3ch01/chunkers.py`:

```python
import re

TEXT = """# Leave Policy
Har employee ko saal me 24 paid leaves milti hain. Leaves 1 April se reset hoti hain.

## Sick Leave
Sick leave ke liye 2 din se zyada ho to doctor certificate chahiye. Sick leave carry forward nahi hoti.

## Work From Home
WFH hafte me 2 din allowed hai. Manager approval zaroori hai. Client visit wale din WFH nahi milega."""

def fixed_chunks(text, size=80, overlap=20):
    """Har chunk me 'size' characters, pichle chunk ke last 'overlap' chars repeat."""
    assert 0 <= overlap < size, "overlap size se chhota hona chahiye"
    chunks, start = [], 0
    step = size - overlap
    while start < len(text):
        chunks.append(text[start:start + size])
        start += step
    return chunks

def recursive_chunks(text, max_len=120, seps=("\n\n", "\n", ". ", " ")):
    """Pehle bade separator se todo; chunk bada ho to agle chhote separator se."""
    if len(text) <= max_len:
        return [text.strip()] if text.strip() else []
    if not seps:  # koi separator nahi bacha -> hard cut
        return [text[i:i + max_len] for i in range(0, len(text), max_len)]
    sep, rest = seps[0], seps[1:]
    parts = text.split(sep)
    chunks, current = [], ""
    for part in parts:
        candidate = current + sep + part if current else part
        if len(candidate) <= max_len:
            current = candidate          # chhote tukde jodte jao
        else:
            if current:
                chunks.append(current.strip())
            if len(part) > max_len:      # akela part hi bada hai -> recurse
                chunks.extend(recursive_chunks(part, max_len, rest))
                current = ""
            else:
                current = part
    if current.strip():
        chunks.append(current.strip())
    return chunks

def sentence_chunks(text, max_sentences=2):
    sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
    return [" ".join(sentences[i:i + max_sentences])
            for i in range(0, len(sentences), max_sentences)]

if __name__ == "__main__":
    for name, chunks in [("FIXED", fixed_chunks(TEXT)),
                         ("RECURSIVE", recursive_chunks(TEXT)),
                         ("SENTENCE", sentence_chunks(TEXT))]:
        print(f"--- {name}: {len(chunks)} chunks ---")
        for c in chunks[:3]:
            print(repr(c[:70]))
```

**Output:**
```
--- FIXED: 6 chunks ---
'# Leave Policy\nHar employee ko saal me 24 paid leaves milti hain. Leav'
'hain. Leaves 1 April se reset hoti hain.\n\n## Sick Leave\nSick leave ke '
' leave ke liye 2 din se zyada ho to doctor certificate chahiye. Sick l'
--- RECURSIVE: 3 chunks ---
'# Leave Policy\nHar employee ko saal me 24 paid leaves milti hain. Leav'
'## Sick Leave\nSick leave ke liye 2 din se zyada ho to doctor certifica'
'## Work From Home\nWFH hafte me 2 din allowed hai. Manager approval zar'
--- SENTENCE: 4 chunks ---
'# Leave Policy\nHar employee ko saal me 24 paid leaves milti hain. Leav'
'## Sick Leave\nSick leave ke liye 2 din se zyada ho to doctor certifica'
'## Work From Home\nWFH hafte me 2 din allowed hai. Manager approval zar'
```

(Display me humne sirf pehle 70 characters dikhaye.) Dekho: fixed ka chunk 2 `"hain. Leaves..."` se shuru hota hai, yani overlap kaam kar raha hai, lekin chunk 1 `"Leav"` pe toot gaya. Recursive ne har section ko saaf-saaf alag kiya. 👌

### 🐛 Bug dhundho

```python
def fixed_chunks(text, size=100, overlap=100):
    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start:start + size])
        start += size - overlap
    return chunks
```

Ye program kabhi khatam nahi hoga! 😱 `size - overlap = 0`, to `start` kabhi aage nahi badhta (**infinite loop**). Isliye humne `assert 0 <= overlap < size` lagaya. Input validation = life saver.

### 🧪 Khud karo (Mission)

- [ ] `fixed_chunks(TEXT, 60, 0)` aur `fixed_chunks(TEXT, 60, 20)` ke chunks count compare karo. Overlap ne kitne extra chunks banaye?
- [ ] `recursive_chunks` me `max_len=50` karo. Kaunse separator tak recursion gaya?
- [ ] `sentence_chunks` ko Hindi danda `।` bhi samjhao (regex me `[.!?।]`), aur ek Hindi paragraph pe test karo.
- [ ] 🌶️ `recursive_chunks` me **overlap** add karo: har naye chunk ke aage pichle chunk ke last 30 characters jodo (word boundary pe kaato, beech me nahi).

> 💡 **Pro tip:** Chunking ke liye ek **default** yaad rakho: *recursive splitter, ~500-800 tokens, ~10-15% overlap.* Phir apne data pe eval karke adjust karo (Chapter 11). "Best chunk size" universal nahi hota, data-dependent hota hai.

✅ **Day 3 done?** → `python tracker/progress.py log L3-CH01 3 "fixed, recursive, sentence chunking + overlap"` 🔥

---

## 📅 Day 4: Chunking 2: Structure-aware, Semantic aur Tradeoffs

### 📖 Samjho

**Strategy 4: Structure-aware (Markdown/HTML/heading-aware) chunking**
- Document ki apni structure use karo: headings (`#`, `##`), HTML `<h1>/<h2>`, DOCX heading styles, legal clauses ("4.2.1").
- Har section ek chunk (bada ho to andar recursive se aur todo).
- **Heading path ko metadata me daalo:** `"Leave Policy > Sick Leave"`. Bonus trick: heading ko chunk ke text me bhi aage jod do, taaki chunk akela padhne pe bhi samajh aaye ("Sick leave carry forward nahi hoti" se pehle "Leave Policy > Sick Leave:"). Ise **contextual chunk header** kehte hain.
- ✅ Policies, manuals, docs, wikis ke liye best. ❌ Kharab formatted PDF (jahan headings pakde hi nahi gaye) pe kaam nahi karta.

**Strategy 5: Semantic chunking**
- Har sentence ka embedding banao. Lagatar do sentences ki similarity dekho. Jahan similarity achanak **gire** (topic badla), wahan kaato.
- Analogy: WhatsApp group me baat cricket se achanak "kal ki party" pe aa gayi: wahi naya chunk. 🏏➡️🎉
- ✅ Topic boundaries pakadta hai, structure na ho tab bhi. ❌ Har sentence embed karna = mehenga aur slow; threshold tune karna padta hai; chunk sizes bahut alag-alag.

**Do aur naam jo interview me aate hain (sirf pehchaan lo):**
- **Parent-document / small-to-big:** chhote chunks se search karo (sharp match), lekin LLM ko unka bada "parent" section bhejo (poora context). Chapter 3 me banayenge.
- **Late chunking / contextual retrieval:** chunk ke saath poore document ka short summary/context jodna taaki chunk akela bhi meaningful ho (Anthropic ka "Contextual Retrieval" blog post isi pe hai, search karein).

### ⚖️ Chunk size tradeoffs (sabse important table)

| | Chhote chunks (100-300 tokens) | Bade chunks (800-1500 tokens) |
|---|---|---|
| Retrieval precision | ✅ Sharp, specific match | ❌ Blur, mixed topics |
| Context completeness | ❌ Aadhi baat, "ye", "uska" kiska? | ✅ Poori baat ek jagah |
| Number of vectors | ❌ Zyada (storage, cost) | ✅ Kam |
| Prompt tokens (top-k=5) | ✅ Kam | ❌ Zyada |
| Achha kis ke liye | FAQ, short facts, product specs | Legal clauses, narratives, how-to guides |

**Chunking choose karne ka decision guide:**

```
Kya document me saaf structure hai (headings/sections/clauses)?
 ├── Haan → Structure-aware chunking (+ bade sections ko recursive se todo)
 └── Nahi → Kya topics ek document me jaldi-jaldi badalte hain (transcripts, chats)?
              ├── Haan → Semantic chunking try karo (eval se confirm karo)
              └── Nahi → Recursive splitter (default) + 10-15% overlap
Tables? → Row-to-text ya Markdown table, alag chunk, type="table" metadata
Code?   → Function/class level pe todo (language-aware splitter)
```

### 💻 Code karo

Chunkers file me ye do functions jodo (`projects/l3ch01/chunkers2.py`):

```python
import math, re
from collections import Counter

from chunkers import TEXT   # Day 3 wala text

def markdown_chunks(text, source):
    """Har heading ek naya chunk; heading path metadata me jaata hai."""
    chunks, path, buf = [], [], []
    def flush():
        body = "\n".join(buf).strip()
        if body:
            chunks.append({"text": body, "metadata": {"source": source, "section": " > ".join(path)}})
    for line in text.splitlines():
        m = re.match(r"^(#{1,6})\s+(.*)", line)
        if m:
            flush(); buf.clear()
            level = len(m.group(1))
            path[:] = path[:level - 1] + [m.group(2).strip()]
        else:
            buf.append(line)
    flush()
    return chunks

# ---- Semantic chunking (toy): jab topic badle tab todo ----
def vec(s):
    return Counter(re.findall(r"\w+", s.lower()))

def cosine(a, b):
    dot = sum(a[w] * b[w] for w in a)
    na = math.sqrt(sum(v * v for v in a.values()))
    nb = math.sqrt(sum(v * v for v in b.values()))
    return dot / (na * nb) if na and nb else 0.0

def semantic_chunks(text, threshold=0.1):
    sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", text) if s.strip() and not s.startswith("#")]
    chunks, current = [], [sents[0]]
    for prev, cur in zip(sents, sents[1:]):
        sim = cosine(vec(prev), vec(cur))
        if sim < threshold:            # topic badla -> naya chunk
            chunks.append(" ".join(current)); current = [cur]
        else:
            current.append(cur)
    chunks.append(" ".join(current))
    return chunks

if __name__ == "__main__":
    for c in markdown_chunks(TEXT, "hr_policy.md"):
        print(c["metadata"]["section"], "|", c["text"][:45])
    print()
    for i, c in enumerate(semantic_chunks(TEXT)):
        print(i, c)
```

**Output:**
```
Leave Policy | Har employee ko saal me 24 paid leaves milti
Leave Policy > Sick Leave | Sick leave ke liye 2 din se zyada ho to docto
Leave Policy > Work From Home | WFH hafte me 2 din allowed hai. Manager appro

0 Har employee ko saal me 24 paid leaves milti hain. Leaves 1 April se reset hoti hain. Sick leave ke liye 2 din se zyada ho to doctor certificate chahiye. Sick leave carry forward nahi hoti.
1 WFH hafte me 2 din allowed hai. Manager approval zaroori hai.
2 Client visit wale din WFH nahi milega.
```

Dekho, markdown chunker ne `"Leave Policy > Sick Leave"` jaisa sundar section path diya. 😍 Semantic (toy) ne "leave" wale sentences jod diye, lekin last WFH sentence alag kar diya, kyunki "Client visit wale din WFH nahi milega" aur "Manager approval zaroori hai" me koi common word nahi. **Ye word-overlap ki kamzori hai.** Real semantic chunking me `vec()` ki jagah sentence embeddings (`sentence-transformers`, L2-CH14) aate hain, jo "meaning" pakadte hain, sirf words nahi.

### 🏁 Sab chunkers ka muqabla

`projects/l3ch01/compare.py`:

```python
from chunkers import TEXT, fixed_chunks, recursive_chunks, sentence_chunks
from chunkers2 import markdown_chunks, semantic_chunks

results = {
    "fixed(80,20)": fixed_chunks(TEXT, 80, 20),
    "recursive(120)": recursive_chunks(TEXT, 120),
    "sentence(2)": sentence_chunks(TEXT, 2),
    "markdown": [c["text"] for c in markdown_chunks(TEXT, "hr.md")],
    "semantic(0.1)": semantic_chunks(TEXT, 0.1),
}
print(f"{'strategy':<16}{'chunks':>7}{'avg_len':>9}{'max_len':>9}  mid-word cut?")
for name, chunks in results.items():
    lens = [len(c) for c in chunks]
    broken = any(c and c[-1].isalnum() and not c.rstrip().endswith(('.', '!', '?')) for c in chunks[:-1])
    print(f"{name:<16}{len(chunks):>7}{sum(lens)/len(lens):>9.1f}{max(lens):>9}  {'haan' if broken else 'nahi'}")
```

**Output:**
```
strategy         chunks  avg_len  max_len  mid-word cut?
fixed(80,20)          6     73.2       80  haan
recursive(120)        3    111.7      118  nahi
sentence(2)           4     83.5      117  nahi
markdown              3     96.0      103  nahi
semantic(0.1)         3     96.0      189  nahi
```

Ye stats sirf "shape" batate hain. **Asli faisla retrieval quality se hota hai**: sawal-jawab ka ek chhota test set banao aur dekho kaunsa chunker sahi chunk top-3 me laata hai. Wo metrics (recall@k, MRR) Chapter 3 me khud likhoge. 📏

### ⚖️ Responsible AI corner

- **Privacy (India DPDP Act 2023, GDPR):** Loading ke time hi decide karo ki personal data (Aadhaar, PAN, phone, salary, health) index hona chahiye ya nahi. Jo data index ho gaya, wo kisi bhi sawal pe bahar aa sakta hai. Zaroorat na ho to **mask/redact** karo (`[PHONE]`, `[AADHAAR]`).
- **Access control metadata:** `access_group` load ke waqt lagao. Baad me "patch" karna bahut mushkil hai.
- **Right to erasure:** Agar kisi employee ka data hatana pade (DPDP/GDPR request), to tumhe pata hona chahiye ki uske **kaunse chunks** kahan hain. Isliye stable `chunk_id` + `source` metadata zaroori hai (delete Chapter 2 me).
- **Copyright / licensing:** Internet se scrape kiya content index karne se pehle uski terms check karo.

### 🧪 Khud karo (Mission)

- [ ] `markdown_chunks` me "contextual chunk header" jodo: har chunk ke text ke aage `f"{section}: "` laga do. Output dekho.
- [ ] `semantic_chunks` ka `threshold` 0.05 aur 0.3 karke dekho. Chunks ki ginti kaise badli? Similarity values print karo.
- [ ] Apne kisi lambe notes/README file pe paanchon chunkers chalao aur comparison table banao.
- [ ] 🌶️ Agar `sentence-transformers` installed hai (L2-CH14), to `vec` + `cosine` ko real embeddings se replace karo aur dekho WFH wale sentences ab saath aate hain ya nahi.

> 💡 **Fun fact:** Bahut si companies me RAG quality ka sabse bada jump fancy model se nahi, balki **better parsing + structure-aware chunking + metadata** se aata hai. Boring kaam, bada asar. 🚀

✅ **Day 4 done?** → `python tracker/progress.py log L3-CH01 4 "markdown, semantic chunking, tradeoffs"` 🔥

---

## 📝 Complete Revision Notes

### Core concepts (1-3 line definitions)

- **RAG (Retrieval-Augmented Generation):** Sawal ke liye relevant text dhoondh ke prompt me daalna, phir LLM se usi context pe answer likhwana. Open-book exam. (Lewis et al., 2020)
- **Fine-tuning:** Model ke weights ko apne data pe aage train karna. Behaviour/style/format ke liye achha; badalte facts ke liye nahi.
- **Long context:** Poore documents prompt me daal dena. Chhote corpus ke liye theek; bade corpus pe cost, latency, access-control problem.
- **Indexing phase (offline):** Load → Clean → Chunk + Metadata → Embed → Store.
- **Query phase (online):** (Rewrite) → Embed query → Retrieve → Rerank → Assemble prompt → Generate with citations.
- **Loader:** File format se text + structure nikalne wala code (pypdf, pdfplumber, python-docx, BeautifulSoup, OCR).
- **OCR:** Image (scanned page) se text nikalna (Tesseract, cloud OCR). Scanned PDF pe normal loader khaali string deta hai.
- **Cleaning:** Header/footer, hyphenation, extra whitespace, boilerplate hatana. Numbers, dates, clause numbers mat udao.
- **Metadata:** Chunk ka label: `source`, `page`, `section`, `date/version`, `access_group`, `doc_type`, `chunk_id`.
- **Chunk:** Document ka chhota tukda jo embed aur retrieve hota hai.
- **Overlap:** Agle chunk me pichle chunk ka end repeat, taaki boundary pe tooti baat bhi kisi ek chunk me poori mile.

### 5 chunking strategies cheat-sheet

| Strategy | Kaise todta hai | ✅ Fayda | ❌ Nuksaan | Best for |
|---|---|---|---|---|
| Fixed-size | Har N chars/tokens | Simple, predictable | Word/sentence beech me toot-ta | Quick baseline |
| Recursive | `\n\n` → `\n` → `. ` → ` ` priority | Natural boundaries + size control | Structure (headings) ka matlab nahi samajhta | **Default choice** |
| Sentence | N sentences per chunk | Sentence kabhi nahi tootta | Size unpredictable | Chat, FAQs |
| Structure-aware | Headings/sections/clauses | Section path metadata, meaningful chunks | Kharab format pe fail | Policies, manuals, wikis |
| Semantic | Similarity girne pe split | Topic shift pakadta hai | Mehenga, threshold tuning | Transcripts, unstructured text |

### Formulas aur numbers

- `step = chunk_size - overlap` (overlap < chunk_size hona hi chahiye, warna infinite loop)
- Approx chunks ≈ `ceil((L - overlap) / step)` jahan L = text length
- 1 token ≈ 4 English characters ≈ 0.75 words (rough; Hinglish/Hindi me zyada tokens)
- Default start: **500-800 tokens, 10-15% overlap**, phir eval se tune
- Cosine similarity = `a·b / (|a| |b|)`

### Format → Loader quick table

| Format | Tool | Yaad rakho |
|---|---|---|
| Digital PDF | `pypdf` / `pdfplumber` / `pymupdf` | Page number metadata |
| Scanned PDF | `pytesseract` + `pdf2image`, cloud OCR | Text length check karke OCR route |
| HTML | `BeautifulSoup` / `html.parser` | nav/footer/script hatao |
| DOCX | `python-docx` | Heading styles se sections |
| Tables | `pdfplumber`, `pandas` | Row → "Header: value" sentence |

### ⚠️ Common galtiyan

- Scanned PDF ko normal loader se padhna aur khaali text chupchaap index kar dena.
- Metadata (khaas kar `source`, `page`, `access_group`) bhool jaana. Baad me citation aur security dono toot-te hain.
- `overlap >= chunk_size` rakh dena (infinite loop / duplicate explosion).
- Har document pe ek hi chunk size thopna; tables aur code ko normal text jaisa kaatna.
- Over-cleaning: ₹, %, dates, clause numbers hata dena.
- Chunk ke stats (avg length) dekh ke "best" chunker chun lena, bina retrieval eval ke.
- Personal data (PII) bina soche index kar dena.

### 🔑 Yaad rakhne wali 5 baatein

1. **RAG for knowledge, fine-tuning for behaviour.** Long context chhote corpus ke liye.
2. **Garbage in, garbage out:** loader output aankh se check karo, khaas kar scanned PDFs aur tables.
3. **Metadata = citation + filtering + security + deletion.** Load ke time hi lagao.
4. **Recursive splitter + 10-15% overlap** achha default; structured docs pe structure-aware better.
5. **Chunk size tradeoff:** chhota = precise lekin adhoora, bada = poora lekin blur. Eval se decide karo.

---

## 🧠 Quiz Time

**Q1.** Company ki leave policy har saal April me badalti hai. Bot ko latest policy pe answer dena hai. RAG ya fine-tuning?
<details><summary>Answer dekho 👀</summary>

**RAG.** Facts badalte hain; RAG me sirf document update karke re-index karo. Fine-tuning har baar retrain mangega aur purane facts weights me fanse reh sakte hain.
</details>

**Q2.** Output kya hoga?
```python
text = "abcdefghij"   # 10 characters
print(len(fixed_chunks(text, size=4, overlap=2)))
```
<details><summary>Answer dekho 👀</summary>

`5`. step = 4 - 2 = 2, to starts = 0, 2, 4, 6, 8 (sab 10 se kam). Chunks: `abcd, cdef, efgh, ghij, ij`. Trick ye hai ki last chunk `ij` chhota hai aur poora `ghij` me already hai (pure duplicate). 😄 Production me aise tail chunk ko skip ya pichle me merge karte hain.
</details>

**Q3.** `pypdf` se ek 20-page PDF load kiya, koi error nahi aaya, lekin bot har sawal pe "mujhe nahi pata" bolta hai. Sabse pehle kya check karoge?
<details><summary>Answer dekho 👀</summary>

Har page ka extracted text length. Shayad PDF **scanned** hai aur `extract_text()` khaali string de raha hai. Fix: OCR route.
</details>

**Q4.** Recursive splitter separators ko kis order me try karta hai aur kyun?
<details><summary>Answer dekho 👀</summary>

Bade se chhote: paragraph (`\n\n`) → line (`\n`) → sentence (`. `) → word (` `) → (last resort) character. Taaki jitna ho sake natural boundary pe kaate aur meaning saath rahe.
</details>

**Q5.** `access_group` metadata kis problem ko solve karta hai?
<details><summary>Answer dekho 👀</summary>

Authorization: retrieval ke time filter lagta hai ki user sirf wahi chunks dekhe jinki usse permission hai. Iske bina RAG confidential data leak kar sakta hai.
</details>

**Q6.** 🐛 Bug dhundho: semantic chunker me `threshold=0.95` rakha. Kya hoga?
<details><summary>Answer dekho 👀</summary>

Lagbhag har sentence pair ki similarity 0.95 se kam hogi, to **har sentence alag chunk** ban jayega. Bahut chhote, context-less chunks. Threshold data pe tune karo (aur real embeddings ke saath values alag range me hoti hain).
</details>

**Q7.** Chhote chunks (150 tokens) ka ek fayda aur ek nuksaan batao.
<details><summary>Answer dekho 👀</summary>

Fayda: retrieval precision (sharp match), kam prompt tokens. Nuksaan: context adhoora ("ye policy" kaunsi?), zyada vectors. Fix: parent-document retrieval ya contextual chunk header.
</details>

---

## 👾 Boss Fight: "Chunk Lab" CLI

**Mission:** Ek command-line tool banao jo kisi bhi folder ke `.md`, `.txt`, `.html` (aur bonus `.pdf`) files load kare, saaf kare, chosen strategy se chunk kare, aur metadata ke saath JSONL file me save kare. Ye file agle chapter me seedha vector DB me jaayegi! 🗃️

**Steps:**
1. `projects/chunk-lab/` folder banao. Andar `loaders.py`, `chunkers.py`, `main.py`.
2. `main.py` `argparse` se le: `--input docs/ --strategy recursive|fixed|sentence|markdown|semantic --size 500 --overlap 50 --out chunks.jsonl`.
3. Har chunk ek JSON line: `{"chunk_id": "...", "text": "...", "metadata": {"source", "page"/"section", "doc_type", "access_group", "char_len"}}`.
4. `chunk_id` stable banao: `f"{source}#{index}"` (ya text ka `hashlib.sha1` short hash).
5. End me summary print karo: files, chunks, avg/max length, kitne files khaali (OCR candidate).
6. `docs/` me 5-6 apni sample files daalo (ek HTML, ek markdown policy, ek lamba txt).

**Done ki pehchaan (acceptance criteria):**
- [ ] Paanchon strategies `--strategy` se chalti hain
- [ ] Har chunk me `source` aur `chunk_id` hai; markdown strategy me `section` path bhi
- [ ] `overlap >= size` dene pe saaf error message aata hai (crash ya infinite loop nahi)
- [ ] Khaali/near-empty documents ki warning list print hoti hai
- [ ] README me ek comparison table (strategy vs chunks vs avg_len) apne data pe

**🌶️ Bonus:** `--pii-mask` flag jo phone numbers (`\b\d{10}\b`) aur emails ko `[PHONE]`/`[EMAIL]` se replace kare, aur kitne mask hue uska count print kare.

> Project ko `projects/chunk-lab/` me rakho, README likho, commit + push karo.

> 🌟 **Signature Project unlock:** Ye chunking **📄 Chat With Your Documents (#2) v2** aur **📚 Padhai Buddy (#7) v2** (lambe lectures) me seedha kaam aayegi. [Signature Projects](../projects/SIGNATURE_PROJECTS.md)

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| RAG vs fine-tuning kab? | RAG: badalta/private knowledge, citations, access control. Fine-tuning: style, format, domain behaviour, latency/cost ke liye chhota model. Aksar dono saath. |
| Bade context window ke baad bhi RAG kyun? | Cost, latency, "lost in the middle", access control, aur corpus context se bada hota hai. RAG relevant tukde bhejta hai. |
| Chunk size kaise choose karoge? | Default (~500-800 tokens, 10-15% overlap) se shuru, phir golden Q&A set pe recall@k compare karke tune. Document type ke hisaab se alag. |
| Overlap kyun? | Boundary pe tooti information kisi ek chunk me poori mil jaaye. Zyada overlap = duplicate + cost. |
| Scanned PDFs kaise handle karoge? | Text length check → OCR (Tesseract/cloud OCR), `ocr=True` metadata, OCR quality spot-check. |
| Tables RAG me kaise? | Row-to-text ("Header: value") ya Markdown table ko alag chunk, `type=table` metadata; zaroorat ho to structured query (SQL) path. |
| Semantic chunking kab worth it? | Unstructured, topic-shifting text (transcripts). Structured docs pe structure-aware sasta aur achha. Eval se prove karo. |

**🏛️ System design question:** *"Ek bank ke 2 lakh internal documents (PDF, scanned forms, Excel, Confluence) ke liye ingestion pipeline design karo."*

Short walkthrough:
1. **Sources & connectors:** SharePoint/Confluence/S3 se pull, har doc ka `last_modified` + hash store karo (sirf badle hue docs re-process).
2. **Router:** file type detect → PDF (text) / PDF (scanned → OCR queue) / Excel (row-to-text) / HTML (boilerplate removal).
3. **Clean + PII redaction** (DPDP/RBI guidelines ke hisaab se), language detect.
4. **Chunk:** structure-aware + recursive fallback; contextual header; stable `chunk_id`.
5. **Metadata:** source, page, section, version/date, `access_group` (source system ke ACL se sync).
6. **Embed + upsert** into vector DB (Chapter 2), batch me, retry ke saath.
7. **Queue-based** (Kafka/SQS) async workers, dead-letter queue for failed files, monitoring dashboard (docs processed, OCR rate, empty-page rate).
8. **Deletion path:** source se doc hata → uske saare `chunk_id` vector DB se delete.

---

## 🌍 Real Duniya me

- **GCC HR/IT helpdesk bots** (Bengaluru/Hyderabad ke bade GCCs me common): Confluence + SharePoint policies ko heading-aware chunking se index karte hain, `access_group` Azure AD/Okta groups se aata hai.
- **Banks aur insurance:** scanned KYC forms aur claim documents OCR (AWS Textract / Azure Document Intelligence) se jaate hain, PII redaction ke baad hi index hote hain.
- **Legal/contract review tools:** clause-level chunking ("Clause 7.2 Termination"), har chunk pe contract ID, party, date metadata.
- **E-commerce (Flipkart/Amazon type):** product specs tables row-to-text karke index, taaki "is phone me 5G hai?" jaisa sawal sahi row pe jaaye.

---

## 📚 Free Resources

- **RAG paper:** Lewis et al. 2020, "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks" (arXiv pe "Retrieval-Augmented Generation Lewis 2020" search karein)
- **"Lost in the Middle: How Language Models Use Long Contexts"** (Liu et al., 2023, arXiv, search karein)
- **Anthropic blog: "Introducing Contextual Retrieval"** (anthropic.com pe search karein)
- **LangChain docs: Text splitters** (python.langchain.com, "text splitters" search karein) ⚠️ API badal sakti hai
- **pypdf docs:** https://pypdf.readthedocs.io/
- **Hugging Face LLM Course:** https://huggingface.co/learn (tokenizers wala hissa, token vs character samajhne ke liye)
- **DeepLearning.AI short courses:** RAG related courses (deeplearning.ai pe "RAG" search karein)

---

## ✅ Chapter Checklist

- [ ] RAG vs fine-tuning vs long context 3 points me samjha sakta hoon
- [ ] RAG ke dono phase (indexing, query) ka diagram bana sakta hoon
- [ ] PDF, HTML, DOCX, table, scanned PDF ke loaders aur unke traps jaanta hoon
- [ ] Cleaning function likh sakta hoon (header/footer, hyphenation, whitespace)
- [ ] Metadata fields aur unka purpose (citation, filter, security, delete) yaad hai
- [ ] Fixed, recursive, sentence, markdown, semantic chunkers khud likhe
- [ ] Overlap aur chunk-size tradeoff samjha sakta hoon
- [ ] Boss Fight "Chunk Lab" GitHub pe push

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  ✂️ CHUNK CHEF  UNLOCKED!  🎉
   +180 XP  ·  Chapter L3-CH01 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L3-CH01
git add . && git commit -m "Complete L3-CH01: RAG loading aur chunking" && git push
```

## ⏭️ Agle Chapter me...

Tumhare paas ab hazaaron saaf, labelled chunks hain. Lekin 10 lakh vectors me se sahi 5 ko **milliseconds** me kaise dhoondoge? Har vector se compare karoge to bot itna slow hoga ki user chai bana ke wapas aa jayega. ☕ Agle chapter me milo **vector databases** se: HNSW ke "highway aur city roads", FAISS, Chroma, Pinecone aur pgvector! 🗃️

👉 [L3-CH02: RAG 2: Vector Databases](ch02-rag-vector-databases.md)
