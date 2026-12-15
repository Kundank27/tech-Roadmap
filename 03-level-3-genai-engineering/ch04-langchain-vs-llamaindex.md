# 🦜 L3-CH04: LangChain vs LlamaIndex

> ⏱️ **Time:** 4 din (2 ghante/din) · 🏅 **Badge:** 🦜 Framework Navigator · ⭐ **XP:** 4 × 20 + 100 = 180
> 🎯 **Is chapter ke baad tum kar paoge:** Ek hi mini-RAG ko teen tareeke se banana (plain Python, LangChain, LlamaIndex), LangChain ke building blocks (Documents, splitters, vector stores, retrievers, prompts, LCEL Runnables) aur LlamaIndex ke building blocks (Documents, Nodes, Settings, VectorStoreIndex, retrievers, postprocessors, query engines, persist) samajhna, framework ka "chupa hua prompt" dekh paana, aur data ke saath decide karna ki kab framework lagana hai, kab nahi, aur lock-in se kaise bachna hai.
> 📌 **Pehle ye aana chahiye:** [L3-CH03: RAG 3: Retrieval Reranking Citations](ch03-rag-retrieval-reranking-citations.md), [L3-CH02: RAG 2: Vector Databases](ch02-rag-vector-databases.md), [L2-CH13: LLM APIs](../02-level-2-ml-early-genai/ch13-llm-apis-claude-openai-gemini.md), [L1-CH06: OOP](../01-level-1-foundation/ch06-oop-classes-objects.md)

---

## 🎬 Kahani: Ghar ka masala vs ready-to-cook packet 🍛

Socho tumhe Sunday ko **pav bhaji** banani hai. Do raaste:

**Raasta 1: Ghar ka masala** 🧄
- Khade masale bhuno, peeso, ratio khud tay karo.
- ✅ Swaad bilkul tumhare control me. Kuch galat hua to pata hai kahan.
- ❌ Time lagta hai. Har baar shuru se.

**Raasta 2: Ready-to-cook packet** 📦
- Packet kholo, paani daalo, 15 minute me bhaji tayyar.
- ✅ Tez! Hazaron logon ne test kiya hua.
- ❌ Masala ka ratio **company ka**. Namak zyada laga to kya hata sakte ho? Packet pe likhe "ingredients" ke peeche kya hai, poora nahi pata. Aur agle mahine company ne recipe badal di, to swaad badal gaya, bina bataye! 😬

LLM apps me **LangChain** aur **LlamaIndex** ready-to-cook packet jaise hain: loaders, splitters, vector stores, LLM providers, retrievers, sab "packet" me ready. Pichhle 3 chapters me tumne sab **khud** banaya (ghar ka masala). Ab sawal: **kab packet, kab ghar ka masala?**

Interview me ye sawal bahut aata hai: "LangChain use kiya hai?" Sabse achha jawab "haan" ya "nahi" nahi, balki: **"Haan, aur ye bhi pata hai kab nahi karna chahiye."** Is chapter me hum ek hi mini-RAG teeno tareekon se banayenge aur imaandari se muqabla karenge. 🦜⚔️🦙

---

## 📅 Day 1: Framework kya deta hai, kya leta hai + Plain Python baseline 🧰

### 📖 Samjho

**LLM framework** = reusable building blocks + bahut saari **integrations** (ready connectors) ka set, taaki common kaam (load, split, embed, store, retrieve, prompt, call LLM, parse) ke liye har baar code na likhna pade.

**Do sabse popular Python frameworks:**

| | 🦜 **LangChain** | 🦙 **LlamaIndex** |
|---|---|---|
| Focus | General LLM apps: chains, tools, agents | **Data + RAG**: ingestion, indexing, querying |
| Core idea | Har cheez ek **Runnable**, `\|` se jodo (LCEL) | **Index** banao, usse **retriever / query engine** nikaalo |
| Ecosystem | **LangGraph** (agents/workflows, L3-CH07), **LangSmith** (tracing/eval, L4-CH06) | LlamaParse (documents parsing), workflows, agents |
| Strong point | Integrations ki lambi list, agents | RAG ke advanced patterns ready (node postprocessors, response synthesis) |

Aur bhi hain (sirf naam pehchaano): **Haystack** (deepset, search/RAG pipelines), **DSPy** (prompts ko "program" ki tarah optimize karna), **Semantic Kernel** (Microsoft), aur provider ke apne SDKs/agent frameworks. Sab tez badalte hain. ⚠️

**Framework kya DETA hai** ✅

| Fayda | Matlab |
|---|---|
| Speed of prototyping | 20-30 lines me RAG demo |
| Integrations | 100+ loaders, vector stores, LLM providers: ek line me switch |
| Common patterns ready | Parent-document, multi-query, rerankers, memory, agents |
| Ecosystem tools | Tracing/eval (LangSmith), parsers (LlamaParse) |
| Team ki common bhasha | Naye log docs padh ke samajh jaate hain |

**Framework kya LETA hai** ❌ ("abstraction tax")

| Nuksaan | Matlab |
|---|---|
| **Chhupe hue prompts** | Default QA prompt me kya likha hai? "Pata nahi" bolna sikhaya hai? Tumhe dekhna padega! |
| **Debugging mushkil** | Error 6 layers andar se aata hai; stack trace lamba |
| **Version churn** | APIs, import paths, package names tez badalte hain; purane tutorials toot jaate hain |
| **Dependencies ka dher** | Supply-chain risk, install size, conflicts |
| **Lock-in** | Core logic framework ke objects me fansa → baad me nikalna mehenga |
| **Provider gotchas** | Wrapper kuch params default se bhej sakta hai jo naya model reject kare (Day 2-3 me dekhenge) |

**Kab kya?** 🧭

| Situation | Suggestion |
|---|---|
| Hackathon / jaldi demo / naya idea test | Framework ✅ |
| Bahut alag data sources (Confluence, Drive, Notion, SQL...) | Framework loaders ✅ (output check karke) |
| Production core logic (retrieval, prompts, guardrails) | **Plain Python ya thin wrapper**, framework sirf edges pe |
| Bahut custom pipeline (tumhara reranker, tumhare gates) | Plain Python ✅ |
| Team pehle se framework pe, aur eval/tests strong | Framework ✅ (versions pin karke) |
| Agents with complex state/branching | LangGraph jaise graph frameworks ✅ (L3-CH07) |

Golden rule 🥇: **pehle plain Python me samjho (jo tumne kar liya!), phir framework use karo.** Jo andar ka kaam samajhta hai, wahi framework ko sahi chala aur debug kar pata hai.

### 💻 Code karo

Sabse pehle **baseline**: ~50 lines ka plain Python mini-RAG. Teeno tareeke isi corpus aur sawalon pe chalenge. `projects/l3ch04/corpus.py`:

```python
# ChaiKart ke 3 policy documents (chhote, taaki output padh sako)
DOCS = {
    "refund.md": (
        "Refund policy: If an order is cancelled before dispatch, the full amount is refunded.\n\n"
        "Refunds reach the original payment method within 5-7 working days. UPI refunds are usually faster.\n\n"
        "Damaged items must be reported within 48 hours with a photo to be eligible for a refund."
    ),
    "delivery.md": (
        "Delivery policy: Orders above Rs 499 get free delivery. Below that, a Rs 40 delivery fee applies.\n\n"
        "Standard delivery takes 30-45 minutes in metro cities. Late deliveries beyond 60 minutes get a Rs 50 coupon."
    ),
    "membership.md": (
        "ChaiKart Gold membership costs Rs 149 per month.\n\n"
        "Gold members get free delivery on all orders and 10 percent cashback, credited within 24 hours."
    ),
}
QUESTIONS = [
    ("How long does a refund take?", "refund.md#0"),
    ("Is delivery free?", "delivery.md#0"),
    ("What do Gold members get?", "membership.md#0"),
    ("What if my food arrives very late?", "delivery.md#1"),
    ("How do I make masala chai at home?", None),           # out-of-scope
]
```

(Documents English me hain kyunki `all-MiniLM-L6-v2` English model hai; Hinglish ke liye multilingual model lo, L2-CH14.)

`projects/l3ch04/mini_rag_plain.py`:

```python
import numpy as np
from sentence_transformers import SentenceTransformer
from corpus import DOCS, QUESTIONS

def chunk(text, max_chars=200):
    """Paragraphs ko jodo jab tak max_chars na ho (L3-CH01 ka simple recursive idea)."""
    chunks, cur = [], ""
    for p in [p.strip() for p in text.split("\n\n") if p.strip()]:
        if cur and len(cur) + len(p) + 2 > max_chars:
            chunks.append(cur)
            cur = p
        else:
            cur = f"{cur}\n\n{p}" if cur else p
    if cur:
        chunks.append(cur)
    return chunks

class PlainRAG:
    def __init__(self, docs, embedder, llm, k=2, min_score=0.30):
        self.chunks = [(f"{src}#{i}", c) for src, text in docs.items() for i, c in enumerate(chunk(text))]
        self.embedder, self.llm, self.k, self.min_score = embedder, llm, k, min_score
        self.vecs = embedder.encode([c for _, c in self.chunks], normalize_embeddings=True)

    def retrieve(self, question):
        q = self.embedder.encode(question, normalize_embeddings=True)
        scores = self.vecs @ q
        return [(self.chunks[i][0], self.chunks[i][1], float(scores[i])) for i in np.argsort(-scores)[:self.k]]

    def build_prompt(self, question, hits):
        sources = "\n".join(f'<source id="{cid}">\n{text}\n</source>' for cid, text, _ in hits)
        return (f"{sources}\n\nSirf upar ke sources se jawab do. Har fact ke baad [source id] lagao. "
                f"Jawab na mile to likho: Mujhe documents me ye jaankari nahi mili.\n\n<question>{question}</question>")

    def ask(self, question):
        hits = [h for h in self.retrieve(question) if h[2] >= self.min_score]    # Gate 1
        if not hits:
            return "Mujhe documents me ye jaankari nahi mili.", []
        return self.llm(self.build_prompt(question, hits)), hits

def fake_llm(prompt):
    """Offline testing: pehle source ka id lauta do (asli me Claude)."""
    first = prompt.split('<source id="')[1].split('"')[0]
    return f"(fake answer) [{first}]"

if __name__ == "__main__":
    rag = PlainRAG(DOCS, SentenceTransformer("all-MiniLM-L6-v2"), fake_llm)
    print("chunks:", [cid for cid, _ in rag.chunks])
    for q, expected in QUESTIONS:
        answer, hits = rag.ask(q)
        top = [(cid, round(s, 2)) for cid, _, s in hits]
        ok = (hits and hits[0][0] == expected) or (not hits and expected is None)
        print(f"{'✅' if ok else '❌'} {q:<38} {top}")
```

**Output:**
```
chunks: ['refund.md#0', 'refund.md#1', 'delivery.md#0', 'delivery.md#1', 'membership.md#0']
✅ How long does a refund take?           [('refund.md#0', 0.66), ('refund.md#1', 0.51)]
✅ Is delivery free?                      [('delivery.md#0', 0.63), ('delivery.md#1', 0.41)]
✅ What do Gold members get?              [('membership.md#0', 0.51)]
✅ What if my food arrives very late?     [('delivery.md#1', 0.34)]
✅ How do I make masala chai at home?     []
```

**Ek sachchi kahani** 📖: pehle humne `min_score=0.35` rakha tha. Tab "What if my food arrives very late?" ka sahi chunk **0.34** pe block ho gaya aur bot ne "pata nahi" bol diya. Out-of-scope chai wale sawal ka sabse bada score sirf 0.22 tha. Dono ko dekh ke threshold **0.30** kiya. Yahi L3-CH03 ka sabak: threshold golden set (in-scope + out-of-scope) dekh ke tune hota hai, andaaze se nahi. 🎯

`fake_llm` ki jagah asli Claude (L2-CH13 wala pattern):

```python
import os
import anthropic

client = anthropic.Anthropic()   # pehle `ant auth login`, ya ANTHROPIC_API_KEY env var
MODEL = os.getenv("LLM_MODEL", "claude-opus-5-5")

def claude_llm(prompt):
    resp = client.messages.create(model=MODEL, max_tokens=16000,
                                  messages=[{"role": "user", "content": prompt}])
    if resp.stop_reason != "end_turn":
        return f"[stop_reason: {resp.stop_reason}]"
    return "".join(b.text for b in resp.content if b.type == "text")

# rag = PlainRAG(DOCS, SentenceTransformer("all-MiniLM-L6-v2"), claude_llm)
```

`llm` ek simple function hai (`prompt → text`). Isliye tests me `fake_llm`, production me `claude_llm`, kal koi aur provider: **PlainRAG ko pata bhi nahi chalega.** Ye "dependency injection" hai, aur Day 4 me lock-in se bachne ka hathiyaar banega. 💉

### 🧪 Khud karo (Mission)

- [ ] `corpus.py` me ek naya document `payment.md` jodo (2 paragraphs: UPI, COD) aur 2 naye sawal. Kya threshold 0.30 ab bhi theek hai?
- [ ] `min_score` ko 0.20 karo. Chai wala out-of-scope sawal kya ab "jawab" paata hai? Ye kyun khatarnak hai?
- [ ] Apni ek "framework kab" table banao: tumhare 3 project ideas, har ek ke liye plain vs framework aur 1 line reason.
- [ ] 🌶️ `PlainRAG` me L3-CH03 ka reranker aur citation validator plug karo (constructor me optional `reranker` aur `validator`). Kitni lines jodni padi?

> 💡 **Pro tip:** Plain Python RAG ka **sabse bada fayda**: `build_prompt` ka output tum print karke dekh sakte ho ki LLM ko **exactly kya** gaya. Framework me bhi ye dekhna seekhna zaroori hai (Day 2-3), warna "bot galat kyun bola" kabhi pata nahi chalega. 🔎

✅ **Day 1 done?** → `python tracker/progress.py log L3-CH04 1 "framework tradeoffs, plain Python mini-RAG baseline"` 🔥

---

## 📅 Day 2: LangChain: Runnables aur LCEL ka pipe 🦜

### 📖 Samjho

LangChain ke building blocks, aur ve tumhare banaye hue kis cheez ke barabar hain:

| LangChain cheez | Kya hai | Tumhara version |
|---|---|---|
| `Document` | `page_content` + `metadata` | L3-CH01 ka `Document` dataclass |
| `RecursiveCharacterTextSplitter` | Recursive chunker | L3-CH01 `recursive_chunks` |
| `Embeddings` (`HuggingFaceEmbeddings`) | Text → vector | `SentenceTransformer.encode` |
| `VectorStore` (`InMemoryVectorStore`, Chroma, FAISS, pgvector...) | Store + similarity search | L3-CH02 Vector Vault |
| `Retriever` | `question → list[Document]` | `retrieve()` |
| `ChatPromptTemplate` | System/human messages ka template | f-string prompts (L2-CH12) |
| Chat model (`ChatAnthropic`, ...) | LLM call | `claude_llm()` |
| `StrOutputParser` | Response → string | `"".join(b.text ...)` |

**LCEL (LangChain Expression Language)** 🔗: har building block ek **Runnable** hai, jiske common methods hain: `.invoke(x)` (ek input), `.batch([x1, x2])` (bahut saare), `.stream(x)` (tukdon me). Runnables ko `|` se jodte hain, bilkul **Linux pipe** jaisa (L1-CH09: `cat log | grep ERROR | wc -l`):

```
{"sources": retriever | format, "question": passthrough}  →  prompt  →  llm  →  parser
```
- Dict `{...}` = do kaam **parallel** me (sources nikaalo, sawal waisa hi aage bhejo).
- `RunnablePassthrough()` = input ko bina badle aage bhejo.
- `RunnableLambda(fn)` = koi bhi Python function Runnable ban jaata hai. (Isi se tum apna custom logic, jaise threshold, chain me daal sakte ho.)

⚠️ LangChain bahut tez badalta hai: packages alag-alag hain (`langchain-core`, `langchain-text-splitters`, `langchain-anthropic`, `langchain-huggingface`, `langchain-community`...), aur import paths versions ke saath badle hain. Purane blog posts ke imports (`from langchain.vectorstores import ...`) aaj kaam na karein to official docs dekho. **Version pin karo!**

### 💻 Code karo

Install (versions pin karna mat bhoolna, `pip freeze > requirements.txt`):
```bash
pip install langchain-core langchain-text-splitters langchain-huggingface langchain-anthropic
```

`projects/l3ch04/rag_langchain.py` (FakeListChatModel ke saath, taaki bina API key ke chale):

```python
# ⚠️ LangChain APIs tez badalti hain: official docs verify karein. Packages: langchain-core,
#    langchain-text-splitters, langchain-huggingface, langchain-anthropic
from langchain_core.documents import Document
from langchain_core.language_models import FakeListChatModel
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda, RunnablePassthrough
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter

from corpus import DOCS, QUESTIONS

# 1) Load + split (har chunk ko apna id do, citations ke liye)
docs = [Document(page_content=text, metadata={"source": src}) for src, text in DOCS.items()]
splitter = RecursiveCharacterTextSplitter(chunk_size=200, chunk_overlap=0, separators=["\n\n", "\n", ". ", " "])
chunks = []
for d in docs:
    for i, c in enumerate(splitter.split_documents([d])):
        c.metadata["chunk_id"] = f"{d.metadata['source']}#{i}"
        chunks.append(c)

# 2) Embed + store
embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2", encode_kwargs={"normalize_embeddings": True})
store = InMemoryVectorStore.from_documents(chunks, embeddings)

# 3) Retriever with threshold (Gate 1)
def retrieve(question, k=2, min_score=0.30):
    return [d for d, score in store.similarity_search_with_score(question, k=k) if score >= min_score]

def format_sources(docs):
    return "\n".join(f'<source id="{d.metadata["chunk_id"]}">\n{d.page_content}\n</source>' for d in docs)

# 4) Prompt + LLM + parser, LCEL "|" se jode
prompt = ChatPromptTemplate.from_messages([
    ("system", "Sirf sources se jawab do. Har fact ke baad [source id] lagao. "
               "Jawab na mile to likho: Mujhe documents me ye jaankari nahi mili."),
    ("human", "{sources}\n\n<question>{question}</question>"),
])
llm = FakeListChatModel(responses=["(fake answer)"] * 10)    # asli: ChatAnthropic(...) neeche dekho

chain = (
    {"sources": RunnableLambda(retrieve) | format_sources, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

if __name__ == "__main__":
    print("chunks:", [c.metadata["chunk_id"] for c in chunks])
    for q, expected in QUESTIONS:
        hits = retrieve(q)
        top = [(d.metadata["chunk_id"], round(s, 2)) for d, s in store.similarity_search_with_score(q, k=2) if s >= 0.30]
        ok = (hits and hits[0].metadata["chunk_id"] == expected) or (not hits and expected is None)
        print(f"{'✅' if ok else '❌'} {q:<38} {top}")
    print(chain.invoke("Is delivery free?"))
    # Exact prompt dekhna (debugging ke liye sabse zaroori!)
    pv = prompt.invoke({"sources": format_sources(retrieve("Is delivery free?")), "question": "Is delivery free?"})
    print(pv.to_messages()[1].content)
```

**Output** (langchain-core 1.9, langchain-huggingface 1.3; FakeListChatModel, isliye bina API key):
```
chunks: ['refund.md#0', 'refund.md#1', 'delivery.md#0', 'delivery.md#1', 'membership.md#0']
✅ How long does a refund take?           [('refund.md#0', 0.66), ('refund.md#1', 0.51)]
✅ Is delivery free?                      [('delivery.md#0', 0.63), ('delivery.md#1', 0.41)]
✅ What do Gold members get?              [('membership.md#0', 0.51)]
✅ What if my food arrives very late?     [('delivery.md#1', 0.34)]
✅ How do I make masala chai at home?     []
(fake answer)
<source id="delivery.md#0">
Delivery policy: Orders above Rs 499 get free delivery. Below that, a Rs 40 delivery fee applies.
</source>
<source id="delivery.md#1">
Standard delivery takes 30-45 minutes in metro cities. Late deliveries beyond 60 minutes get a Rs 50 coupon.
</source>
<question>Is delivery free?</question>
```

**Kya seekha?** 🔍
- Results **plain Python jaise hi** (same chunks, same scores). Kyunki humne splitter ke separators, embedding model aur threshold **khud** set kiye. Framework ne sirf "plumbing" ki.
- `(fake answer)` = poori chain (retrieve → format → prompt → LLM → parser) chal gayi, bina API key ke. Tests aise hi likhte hain. ✅
- Aakhri hissa **exact prompt** hai jo LLM ko jaata. Ye dekhna sabse zaroori aadat hai: prompt tumhara hai (system message tumne likha), koi chhupa default nahi.
- Gate 1 (threshold) humne `retrieve()` function me khud likha aur `RunnableLambda` se chain me daala. Custom logic framework me aise hi ghusaate hain.

**Asli Claude ke saath:**

```python
import os
from langchain_anthropic import ChatAnthropic

llm = ChatAnthropic(model=os.getenv("LLM_MODEL", "claude-opus-5-5"), max_tokens=16000)
# chain wahi rahega: {...} | prompt | llm | StrOutputParser()
print(chain.invoke("Is delivery free?"))
for piece in chain.stream("How long does a refund take?"):    # streaming bhi free me
    print(piece, end="", flush=True)
```

⚠️ **Provider gotcha check** (langchain-anthropic 1.9 ka source padh ke): `ChatAnthropic` `temperature`/`top_p`/`top_k` tabhi bhejta hai jab tum set karo. Current Claude models ye sampling params reject karte hain (L2-CH11), isliye **inhe set mat karo**. Reasoning depth (`effort`) ke liye wrapper ka parameter docs me verify karein. Purane package versions ka behaviour alag ho sakta hai: **version pin karo aur ek real call se test karo.**

### 🧪 Khud karo (Mission)

- [ ] `chain.batch(["Is delivery free?", "What do Gold members get?"])` chalao. Ek call me do jawab!
- [ ] `RecursiveCharacterTextSplitter` me `chunk_size=80` karo. Chunks kaise badle? Plain Python ke `chunk()` se compare karo.
- [ ] Chain me ek `RunnableLambda` jodo jo retrieved sources khaali hon to LLM call se **pehle** "pata nahi" lauta de. (Hint: `RunnableBranch` ya ek function jo dict check kare; docs dekho.)
- [ ] 🌶️ `InMemoryVectorStore` ki jagah L3-CH02 ka Chroma lagao (`langchain-chroma` package; verify karein). Kitni lines badli?

> 💡 **Pro tip:** LCEL ke `|` me jab error aaye, chain ko **tod ke** chalao: pehle `retrieve(q)`, phir `format_sources(...)`, phir `prompt.invoke({...})`, phir `llm.invoke(...)`. Har step ka output dekho. Ek lambi chain ko ek saath debug karna = andhere me sui dhoondhna. 🪡

✅ **Day 2 done?** → `python tracker/progress.py log L3-CH04 2 "LangChain: Documents, splitter, vector store, LCEL chain"` 🔥

---

## 📅 Day 3: LlamaIndex: Index, Retriever aur Query Engine 🦙

### 📖 Samjho

LlamaIndex ki soch: **"pehle data ko index karo, phir us index se sawal poochho."**

| LlamaIndex cheez | Kya hai | Tumhara version |
|---|---|---|
| `Document` | Poora source (text + metadata) | Loaded file |
| `Node` (`TextNode`) | Chunk + metadata + relationships (parent/next/prev) | Chunk + `parent_id` |
| `NodeParser` (`SentenceSplitter`) | Chunker (size **tokens** me) | L3-CH01 chunkers |
| `Settings` | Global config: `llm`, `embed_model`, chunk size | Constructor args |
| `VectorStoreIndex` | Nodes + embeddings + vector store | Vector Vault |
| Retriever (`index.as_retriever`) | `question → list[NodeWithScore]` | `retrieve()` |
| Node postprocessor (`SimilarityPostprocessor`, rerankers) | Retrieval ke baad filter/rerank | Gate 1, reranker, MMR |
| Query engine (`index.as_query_engine`) | Retrieve + prompt + LLM + jawab, ek saath | `PlainRAG.ask()` |
| `response.source_nodes` | Jawab ke saath use hue chunks + scores | Citations ka maal |
| `StorageContext.persist` / `load_index_from_storage` | Disk pe save/load | `faiss.write_index` |

**Response synthesis modes** (query engine me `response_mode`): jaise `compact` (chunks ko jod ke kam LLM calls), `refine` (har chunk pe jawab ko sudhaarte jao), `tree_summarize` (bahut chunks ka summary). Matlab: **ek sawal pe kitne LLM calls honge, ye mode decide karta hai.** Cost ke liye ye jaanna zaroori hai! 💸 (Exact modes aur defaults docs me verify karein.)

⚠️ Bahut se defaults **global `Settings`** se aate hain. Agar tumne `Settings.embed_model` set nahi kiya, to library apna default embedding provider use karne ki koshish kar sakti hai (aksar ek paid API). Hamesha explicitly set karo. 🔐

### 💻 Code karo

Install:
```bash
pip install llama-index-core llama-index-embeddings-huggingface llama-index-llms-anthropic
```

`projects/l3ch04/rag_llamaindex.py` (MockLLM ke saath, bina API key):

```python
# ⚠️ LlamaIndex APIs tez badalti hain: official docs verify karein. Packages: llama-index-core,
#    llama-index-embeddings-huggingface, llama-index-llms-anthropic
from llama_index.core import Document, Settings, StorageContext, VectorStoreIndex, load_index_from_storage
from llama_index.core.llms import MockLLM
from llama_index.core.node_parser import SentenceSplitter
from llama_index.core.postprocessor import SimilarityPostprocessor
from llama_index.embeddings.huggingface import HuggingFaceEmbedding

from corpus import DOCS, QUESTIONS

# 1) Global settings: kaunsa embedding model, kaunsa LLM
Settings.embed_model = HuggingFaceEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")
Settings.llm = MockLLM(max_tokens=20)          # asli: Anthropic(...) neeche dekho

# 2) Documents -> nodes (chunks) -> index, ek line me
docs = [Document(text=text, metadata={"source": src}) for src, text in DOCS.items()]
index = VectorStoreIndex.from_documents(docs, transformations=[SentenceSplitter(chunk_size=64, chunk_overlap=0)])

# 3) Retriever + threshold
retriever = index.as_retriever(similarity_top_k=2)
cutoff = SimilarityPostprocessor(similarity_cutoff=0.30)

# 4) Query engine: retrieve + prompt + LLM ek saath; source_nodes = citations ka maal
query_engine = index.as_query_engine(similarity_top_k=2, node_postprocessors=[cutoff])

if __name__ == "__main__":
    for q, expected in QUESTIONS:
        nodes = cutoff.postprocess_nodes(retriever.retrieve(q))
        top = [(n.node.metadata["source"], round(n.score, 2)) for n in nodes]
        ok = (nodes and nodes[0].node.metadata["source"] == expected.split("#")[0]) if expected else not nodes
        print(f"{'✅' if ok else '❌'} {q:<38} {top}")
    resp = query_engine.query("Is delivery free?")
    print("sources:", [(n.node.metadata["source"], round(n.score, 2)) for n in resp.source_nodes])
    print("prompt keys:", list(query_engine.get_prompts().keys()))
    index.storage_context.persist(persist_dir="./li_storage")          # disk pe save
    again = load_index_from_storage(StorageContext.from_defaults(persist_dir="./li_storage"))
    print("reloaded nodes:", len(again.docstore.docs))
```

**Output** (llama-index-core 0.14; MockLLM, isliye bina API key; HF warning lines hata di):
```
✅ How long does a refund take?           [('refund.md', 0.66)]
✅ Is delivery free?                      [('delivery.md', 0.52)]
✅ What do Gold members get?              [('membership.md', 0.53)]
❌ What if my food arrives very late?     []
✅ How do I make masala chai at home?     []
sources: [('delivery.md', 0.52)]
prompt keys: ['response_synthesizer:text_qa_template', 'response_synthesizer:refine_template', 'response_synthesizer:chat_content_qa_template', 'response_synthesizer:chat_content_refine_template']
reloaded nodes: 3
```

**Ruko! Ek ❌ kyun?** 🕵️ Same documents, same embedding model, same threshold, phir bhi "late delivery" wala sawal fail. Andar jhaank ke dekha to **do chhupe defaults** mile:

1. **Har document ek hi node bana** (`reloaded nodes: 3`, plain me 5 chunks the). `SentenceSplitter` ka `chunk_size` **tokens** me hai aur hamare docs chhote hain, to split hi nahi hue. Ab "late delivery" ki line "free delivery" ke saath ek node me hai, aur embedding "average" ho gaya.
2. **Metadata embedding text me jud jaata hai.** Node ka embed hone wala text asli me aisa tha:
   ```
   source: delivery.md

   Delivery policy: Orders above Rs 499 get free delivery. ...
   ```
   Dono ki wajah se score **0.28** aaya (threshold 0.30) → block. 😬

**Fix (humne chala ke check kiya):** `SentenceSplitter(chunk_size=40)` + `Document(..., excluded_embed_metadata_keys=["source"])` → 5 nodes, aur late wala sawal **0.34** pe pass, bilkul plain jaisa. (Chunk size itna chhota karne pe LlamaIndex "metadata length close to chunk size" ki warning deta hai; asli documents me chunk size bada hi rakhoge.)

**Teesra chhupa default: QA prompt.** `get_prompts()["response_synthesizer:text_qa_template"].get_template()` print kiya to ye mila:
```
Context information is below.
---------------------
{context_str}
---------------------
Given the context information and not prior knowledge, answer the query.
Query: {query_str}
Answer:
```
Isme **na "pata nahi" ka instruction, na citations ka.** Production me apna template set karo (`update_prompts`). Yahi "packet ke ingredients padho" wala sabak hai! 🧂

**Asli Claude ke saath:**

```python
import os
from llama_index.core import Settings
from llama_index.llms.anthropic import Anthropic

Settings.llm = Anthropic(model=os.getenv("LLM_MODEL", "claude-opus-5-5"), max_tokens=16000)
resp = query_engine.query("Is delivery free?")
print(resp.response)
for n in resp.source_nodes:
    print(f"📌 {n.node.metadata['source']} (score {n.score:.2f})")
```

⚠️ **Provider gotcha check** (llama-index-llms-anthropic 0.13 ka source padh ke): is class ka default `temperature` **0.1** hai, aur wo use sirf ek **andar likhi model list** (jisme `claude-opus-5-5`, `claude-haiku-5-5` jaise current models hain) ke liye hatata hai. Matlab: koi **naya model ID** jo tumhare installed package version ki list me nahi hai, us pe ye `temperature` bhej dega aur Claude **400 error** dega. Ilaaj: package upgrade karo (aur pin karo), aur naya model lagane se pehle ek real test call chalao. Wrapper ke andar kya jaata hai, ye jaanna kyun zaroori hai, ab samajh aaya? 😉

### 🧪 Khud karo (Mission)

- [ ] `query_engine.get_prompts()` ka `"response_synthesizer:text_qa_template"` print karo (`.get_template()`). Kya usme "jawab na mile to pata nahi bolo" jaisa instruction hai? Nahi hai to apna template set karo (`query_engine.update_prompts({...})`; docs verify karein).
- [ ] `response_mode="refine"` aur `"compact"` ke saath 3 chunks pe query karo (asli LLM ke saath). LLM calls ki ginti kaise naapoge? (Hint: LlamaIndex ke callbacks/instrumentation ya provider dashboard)
- [ ] `SentenceSplitter(chunk_size=32)` karke nodes ginlo. `node.relationships` me kya dikhta hai?
- [ ] 🌶️ LlamaIndex ka ek reranker postprocessor (cross-encoder based, docs me dhoondo, jaise `SentenceTransformerRerank`) jodo aur L3-CH03 ke `rerank.py` se compare karo.

> 💡 **Pro tip:** `response.source_nodes` ko UI me "📌 Sources" ke roop me **hamesha dikhao**. Lekin yaad rakho: source_nodes = "jo chunks LLM ko diye gaye", **na ki** "jo chunks jawab ko support karte hain". Sentence-level citations ke liye L3-CH03 ka validator ya native citations chahiye. 🧾

✅ **Day 3 done?** → `python tracker/progress.py log L3-CH04 3 "LlamaIndex: Settings, index, retriever, query engine, persist"` 🔥

---

## 📅 Day 4: Muqabla + Lock-in se bachao 🥊🔓

### 📖 Samjho

**Ek hi port, teen adapters** 🔌: "Ports and adapters" (hexagonal architecture) ka simple idea: tumhara core code ek **chhote interface** (port) se baat kare, jaise `retrieve(question) -> list[(source, score)]` aur `llm(prompt) -> text`. Peeche plain Python ho, LangChain ho, ya LlamaIndex, ye ek **adapter** ki baat hai. Kal framework badla to sirf adapter badlega, core nahi.

```
         ┌──────────────── tumhara core (prompts, gates, citations, eval) ────────────────┐
         │                                                                                │
         │   retrieve(q) -> [(source, score)]           llm(prompt) -> text               │
         └───────────┬───────────────┬──────────────┬─────────────┬───────────────────────┘
                     │               │              │             │
             PlainAdapter   LangChainAdapter  LlamaIndexAdapter  ClaudeAdapter / FakeLLM
```

**Lock-in se bachne ke 6 niyam:**
1. **Prompts tumhare repo me** (files ya constants), framework ke defaults pe nahi.
2. **Core logic (gates, citations, guardrails) plain Python me**, framework sirf edges pe (loaders, integrations).
3. **Versions pin** (`==` in `requirements.txt` / lock file). Upgrade = alag PR.
4. **Eval suite** (L3-CH03 golden set) har upgrade pe chale. Metrics gire to upgrade rok do.
5. **Framework objects ko core ke andar mat failao** (har function me `Document`/`NodeWithScore` nahi; apne dataclass me convert karo).
6. **Data framework-neutral format me** (JSONL chunks, apna vector DB), taaki re-index bina framework ke ho sake.

**Kaise pata chale framework "chupke se" kuch kar raha hai?** 🕵️
- Exact prompt print karo (LangChain: `prompt.invoke(...)`; LlamaIndex: `get_prompts()`).
- Debug/trace mode on karo (LangChain me global debug flag aur LangSmith; LlamaIndex me callbacks/instrumentation; exact naam docs me verify karein).
- Provider dashboard pe request logs / token counts dekho.
- Network calls: kya koi telemetry ya default paid embedding API call ho rahi hai? Corporate data ke saath ye compliance issue hai!

### 💻 Code karo

Teeno implementations ek hi "port" ke peeche, same sawalon pe. `projects/l3ch04/compare.py`:

```python
from pathlib import Path

from sentence_transformers import SentenceTransformer

from corpus import DOCS, QUESTIONS

# Teeno ko ek hi "port" ke peeche rakho: retrieve(question) -> [(source_file, score)]
def plain_retriever():
    from mini_rag_plain import PlainRAG, fake_llm
    rag = PlainRAG(DOCS, SentenceTransformer("all-MiniLM-L6-v2"), fake_llm)
    return lambda q: [(cid.split("#")[0], s) for cid, _, s in rag.retrieve(q) if s >= 0.30]

def langchain_retriever():
    import rag_langchain as lc
    return lambda q: [(d.metadata["source"], s) for d, s in lc.store.similarity_search_with_score(q, k=2) if s >= 0.30]

def llamaindex_retriever():
    import rag_llamaindex as li
    return lambda q: [(n.node.metadata["source"], n.score) for n in li.cutoff.postprocess_nodes(li.retriever.retrieve(q))]

def code_lines(path):
    """Asli code lines: khaali aur comment lines nahi gine."""
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    return sum(1 for l in lines if l.strip() and not l.strip().startswith("#"))

impls = [("plain", plain_retriever, "mini_rag_plain.py"),
         ("langchain", langchain_retriever, "rag_langchain.py"),
         ("llamaindex", llamaindex_retriever, "rag_llamaindex.py")]

answers = {}
print(f"{'impl':<11}{'top-1 sahi':>11}{'code lines':>12}")
for name, build, path in impls:
    retrieve = build()
    tops = []
    for q, expected in QUESTIONS:
        hits = retrieve(q)
        tops.append(hits[0][0] if hits else None)
    answers[name] = tops
    correct = sum(t == (e.split("#")[0] if e else None) for t, (_, e) in zip(tops, QUESTIONS))
    print(f"{name:<11}{correct:>8}/{len(QUESTIONS)}{code_lines(path):>12}")

print("Teeno ka top-1 har sawal pe same?", answers["plain"] == answers["langchain"] == answers["llamaindex"])
```

**Output:**
```
impl        top-1 sahi  code lines
plain             5/5          45
langchain         5/5          44
llamaindex        4/5          25
Teeno ka top-1 har sawal pe same? False
```

**Teen sabak** 🎓:
1. **LlamaIndex sabse chhota (25 lines)**: index + retriever + query engine + persist, sab ready. Prototyping speed ka asli fayda yahi hai.
2. Lekin **defaults ki wajah se ek sawal fail** (Day 3 wala chunking + metadata issue). Chhota code ≠ sahi code. Same golden set pe naape bina ye kabhi pata nahi chalta.
3. **Plain aur LangChain barabar lines**, kyunki dono me humne chunk IDs, threshold aur prompt khud likhe. Framework tab "chhota" lagta hai jab tum uske defaults maan lete ho, aur defaults hi sabse bada risk hain.

(`code lines` me test/demo wala `__main__` hissa bhi gina hai; ye exact science nahi, sirf andaaza hai.)

**Imaandaar scorecard** (is chhote experiment + general experience se; tumhare project pe alag ho sakta hai):

| | Plain Python | LangChain | LlamaIndex |
|---|---|---|---|
| Pehla demo kitni jaldi | Medium | Tez | **Sabse tez** (RAG ke liye) |
| Prompt pe control | **Poora** | Achha (templates tumhare) | Defaults chhupe; override karna padta hai |
| Debugging | **Aasaan** | Medium | Medium |
| Integrations | Khud likho | **Bahut saare** | **Bahut saare** (data/RAG pe focus) |
| Version churn ka asar | Kam | Zyada | Zyada |
| Dependencies | Kam | Zyada | Zyada |
| Advanced RAG patterns ready | Khud likho | Kuch | **Bahut** |
| Agents / complex workflows | Khud likho | LangGraph (L3-CH07) | Workflows/agents |

### ⚖️ Responsible AI corner

- **Chhupe hue prompts = chhupa hua behaviour:** default QA template me "pata nahi" ya "sources ke instructions mat maano" na ho to hallucination aur prompt injection ka risk. **Har default prompt padho**, zaroorat ho to apna do.
- **Data kahan ja raha hai?** Framework ka default embedding model ek paid cloud API ho sakta hai; tracing tools (LangSmith jaise) prompts aur documents apne servers pe bhejte hain. Company data (DPDP Act 2023 / client contracts) ke saath ye **explicitly approve** karwao; tracing me PII masking karo.
- **Supply chain:** zyada dependencies = zyada attack surface. Versions pin karo, `pip-audit` jaise tools chalao, unknown community plugins se bacho (L4-CH09).

### 🧪 Khud karo (Mission)

- [ ] `compare.py` chalao. Phir `corpus.py` me 2 documents aur 4 sawal jodo aur dobara chalao. Ab bhi teeno same jawab dete hain? Kahin alag hua to kyun? (Hint: chunking!)
- [ ] Ek `LLM` port banao (`typing.Protocol` with `__call__(prompt) -> str`) aur teen adapters: `FakeLLM`, `ClaudeLLM` (anthropic SDK), `LangChainLLM` (ChatAnthropic wrap karke). `PlainRAG` me teeno swap karke chalao.
- [ ] Apne `requirements.txt` me sab framework packages `==` ke saath pin karo (`pip freeze | grep -i -E "langchain|llama"`).
- [ ] 🌶️ Ek **ADR (Architecture Decision Record)** likho: `docs/adr-001-rag-framework.md`: Context, Options (plain/LangChain/LlamaIndex), Decision, Consequences. Real companies me bade technical faisle aise hi likhe jaate hain. 📝

> 💡 **Pro tip:** Interview me agar poochhe "LangChain achha hai ya bura?", to bolo: *"Prototyping aur integrations ke liye bahut kaam ka. Production me main core logic (prompts, retrieval gates, citations, guardrails) apne control me rakhta hoon, framework ko thin adapter ke peeche, versions pinned aur eval gate ke saath."* Isse pata chalta hai tumne asli me production socha hai. 🎯

✅ **Day 4 done?** → `python tracker/progress.py log L3-CH04 4 "3-way comparison, ports and adapters, lock-in rules"` 🔥

---

## 📝 Complete Revision Notes

### Core concepts
- **LLM framework:** reusable building blocks + integrations (loaders, vector stores, LLMs, retrievers, agents).
- **LangChain:** general-purpose; har cheez **Runnable** (`invoke`, `batch`, `stream`); **LCEL** = `|` se jodo. Ecosystem: LangGraph (agents/workflows), LangSmith (tracing/eval).
- **LlamaIndex:** data/RAG-first; `Document → Node → VectorStoreIndex → retriever / query engine`; `Settings` global config; `source_nodes`; node postprocessors.
- **Abstraction tax:** chhupe prompts, mushkil debugging, version churn, dependencies, lock-in, provider gotchas.
- **Ports and adapters:** core code chhote interfaces se baat kare; framework/provider adapters peeche.
- **Dependency injection:** `llm`/`retriever` bahar se do → tests me fake, prod me real.
- **ADR:** bade technical faisle ka chhota document (context, options, decision, consequences).

### Cheat-sheet: same kaam, teen tareeke

| Kaam | Plain Python | LangChain | LlamaIndex |
|---|---|---|---|
| Document | `{"text", "metadata"}` / dataclass | `Document(page_content, metadata)` | `Document(text, metadata)` |
| Chunk | apna `chunk()` | `RecursiveCharacterTextSplitter(...).split_documents` | `SentenceSplitter(chunk_size=...)` (tokens) |
| Embed | `SentenceTransformer.encode` | `HuggingFaceEmbeddings(...)` | `HuggingFaceEmbedding(...)` via `Settings.embed_model` |
| Store | NumPy / FAISS / Chroma | `InMemoryVectorStore.from_documents` (ya Chroma, FAISS...) | `VectorStoreIndex.from_documents` |
| Retrieve | `vecs @ q` + top-k | `store.similarity_search_with_score` / `as_retriever()` | `index.as_retriever(similarity_top_k=k)` |
| Threshold | `if score >= t` | khud filter / retriever options | `SimilarityPostprocessor(similarity_cutoff=t)` |
| Prompt | f-string | `ChatPromptTemplate.from_messages` | `get_prompts()` / `update_prompts()` |
| LLM | `anthropic` SDK | `ChatAnthropic(...)` | `Anthropic(...)` via `Settings.llm` |
| Pipeline | function calls | `{...} \| prompt \| llm \| StrOutputParser()` | `index.as_query_engine(...)` |
| Sources | apne hits | retrieved `Document`s | `response.source_nodes` |
| Save/load | JSON + `.npy` | vector store ke hisaab se | `storage_context.persist` / `load_index_from_storage` |

### ⚠️ Common galtiyan
1. Purane tutorial ke imports copy karna (packages/paths badal gaye).
2. Versions pin na karna → ek din achanak sab toot jaana.
3. Framework ka default prompt bina padhe production me bhejna.
4. `Settings.embed_model` set na karna → galat/paid default embedding.
5. Framework objects poore codebase me failana (lock-in).
6. Lambi LCEL chain ko ek saath debug karna (tod ke chalao).
7. "Framework me hai to sahi hi hoga" maan lena: eval phir bhi chahiye.
8. Bina samjhe "framework vs plain" pe religious ladaai. 😄 Trade-offs bolo.

### 🔑 Yaad rakhne wali 5 baatein
1. **Pehle plain Python me samjho, phir framework.** Andar ka kaam samjhoge to framework debug kar paoge.
2. **Framework = speed + integrations; keemat = control, debugging, churn, lock-in.**
3. **Chhupe prompt aur defaults hamesha dekho** (prompt print, `get_prompts()`, traces).
4. **Ports and adapters + pinned versions + eval gate** = framework use karo, ghulaam mat bano.
5. **Core logic (gates, citations, guardrails) tumhare control me**, framework edges pe.

---

## 🧠 Quiz Time

**Q1.** LCEL me `{"sources": retriever | format_sources, "question": RunnablePassthrough()}` kya karta hai?
<details><summary>Answer dekho 👀</summary>

Ek hi input (sawal) se do cheezein **parallel** banata hai: `sources` (retriever → formatter) aur `question` (sawal waisa ka waisa). Output ek dict hai jo prompt template ke `{sources}` aur `{question}` bharta hai.
</details>

**Q2.** LlamaIndex me `Settings.embed_model` set kiye bina `VectorStoreIndex.from_documents(docs)` chalaya. Kya risk hai?
<details><summary>Answer dekho 👀</summary>

Library apna **default** embedding provider use karne ki koshish kar sakti hai (aksar ek paid cloud API, jisko key chahiye). Ya to error aayega, ya tumhara data bina soche bahar chala jaayega, aur query time pe alag model use hua to results bigdenge. Hamesha explicitly set karo.
</details>

**Q3.** `response.source_nodes` me 2 chunks hain. Kya iska matlab hai ki jawab ki har line in chunks se supported hai?
<details><summary>Answer dekho 👀</summary>

Nahi. `source_nodes` = jo chunks LLM ko **diye gaye**. LLM ne unke bahar se bhi kuch likh diya ho sakta hai. Sentence-level support ke liye citation validator / native citations / LLM judge chahiye (L3-CH03, L3-CH11).
</details>

**Q4.** 🐛 Bug dhundho: ek blog se ye copy kiya aur `ModuleNotFoundError` aaya:
```python
from langchain.vectorstores import FAISS
from langchain.embeddings import HuggingFaceEmbeddings
```
<details><summary>Answer dekho 👀</summary>

Purane import paths hain. LangChain ne integrations alag packages me shift kiye (jaise `langchain-community`, `langchain-huggingface`). Current docs dekho, sahi package install karo, aur versions pin karo.
</details>

**Q5.** Team ka LangChain upgrade karte hi bot ke jawab "thode alag" aane lage, koi error nahi. Kaise pakdoge ki kya badla?
<details><summary>Answer dekho 👀</summary>

Golden set eval (recall@k, answer accuracy) purane vs naye version pe chalao; exact prompts print/trace karke diff karo (default prompt ya splitter behaviour badla?); upgrade ko alag PR me rakho aur metrics gire to rollback.
</details>

**Q6.** "Ports and adapters" se lock-in kaise kam hota hai?
<details><summary>Answer dekho 👀</summary>

Core code sirf chhote interfaces (`retrieve`, `llm`) jaanta hai. Framework/provider ek adapter ke peeche hai. Badalna ho to sirf adapter badlo; core, prompts, gates aur tests waise hi rehte hain.
</details>

**Q7.** Kab framework **nahi** lagana chahiye? 2 situations.
<details><summary>Answer dekho 👀</summary>

(1) Pipeline bahut custom hai (apne gates, reranker, citation logic) aur framework ka abstraction beech me aata hai. (2) Chhota, critical production service jahan dependencies, debugging aur version churn ka risk fayde se zyada hai. (Aur jab team ko andar ka kaam hi nahi samajh aata: pehle plain me samjho.)
</details>

---

## 👾 Boss Fight: "Teen Tareeke, Ek Sach" ⚔️📜

**Mission:** Apne L3-CH03 wale documents aur golden set pe **ek hi RAG ko teen implementations** me banao (plain, LangChain, LlamaIndex), sab ko ek hi `Retriever`/`LLM` port ke peeche rakho, metrics se compare karo, aur ek **ADR** me final faisla likho.

**Steps:**
1. Structure:
   ```
   projects/framework-faceoff/
   ├── README.md                   # results table + ADR ka link
   ├── requirements.txt            # SAB versions pinned (==)
   ├── core/
   │   ├── ports.py                # Retriever, LLM protocols + Hit dataclass (framework-neutral)
   │   ├── prompts.py              # tumhare prompts (framework defaults nahi)
   │   └── rag.py                  # gates, prompt build, citation check (L3-CH03) — sirf ports use kare
   ├── adapters/
   │   ├── plain_adapter.py
   │   ├── langchain_adapter.py
   │   ├── llamaindex_adapter.py
   │   └── llms.py                 # FakeLLM, ClaudeLLM
   ├── eval/run_eval.py            # golden set: recall@k, MRR, IDK accuracy, latency per impl
   ├── docs/adr-001-rag-framework.md
   └── tests/                      # FakeLLM se, bina API key
   ```
2. `core/` me **ek bhi** `langchain` ya `llama_index` import nahi hona chahiye (test likho jo ye check kare: `grep`/AST se).
3. Teeno adapters same chunk size/overlap aur same embedding model use karein (fair muqabla).
4. `run_eval.py`: har impl ka recall@3, MRR, out-of-scope pe IDK accuracy, p50/p95 retrieval latency, aur `code_lines`.
5. Har framework ka **default** QA prompt print karke README me likho: usme kya hai, kya missing hai.
6. ADR: Context, Options, Decision, Consequences (lock-in plan ke saath).

**Done ki pehchaan (acceptance criteria):**
- [ ] Teeno implementations `--impl plain|langchain|llamaindex` flag se ek hi CLI se chalti hain
- [ ] `core/` framework-free hai (test se proven)
- [ ] Eval table README me (teeno impl, same golden set)
- [ ] Framework defaults (prompt, chunking) ka analysis README me
- [ ] Sab dependencies pinned; `pytest` bina API key ke green
- [ ] ADR likha gaya, decision data pe based

**🌶️ Bonus:** Teeno me L3-CH03 ka cross-encoder reranker jodo: kis implementation me sabse aasaani se juda? 🌶️🌶️ Upgrade drill: kisi ek framework ka version badlo (naye minor version pe), eval chalao, aur "upgrade report" likho (kya toota, metrics badle ya nahi).

> Commit karo: `git add projects/framework-faceoff && git commit -m "Framework faceoff: plain vs LangChain vs LlamaIndex + ADR" && git push`

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| LangChain vs LlamaIndex me fark? | LangChain general-purpose (Runnables/LCEL, tools, agents; LangGraph, LangSmith). LlamaIndex data/RAG-first (indexes, retrievers, query engines, node postprocessors). Dono overlap karte hain; choice use case aur team pe. |
| LCEL kya hai? | LangChain Expression Language: Runnables ko `\|` se jodna; har Runnable me `invoke/batch/stream`; dict se parallel steps. |
| Framework ke nuksaan? | Chhupe defaults/prompts, debugging mushkil, version churn, dependencies, lock-in, provider-specific gotchas. |
| Production me framework kaise use karoge? | Thin adapters ke peeche, core logic (prompts, gates, citations, guardrails) apne control me, versions pinned, eval gate har upgrade pe, tracing with PII masking. |
| Framework ka hidden prompt kaise dekhoge? | LangChain: prompt `invoke` karke messages print, debug/tracing; LlamaIndex: `query_engine.get_prompts()`; provider logs. |
| Bina framework RAG kyun? | Full control, aasaan debugging, kam dependencies, custom pipelines; RAG ke core parts (retrieve, prompt, LLM) chhote hain. |
| Framework upgrade safely kaise? | Alag branch/PR, lock file update, golden-set eval + tests, prompt diff, staged rollout, rollback plan. |

**🏛️ System design:** *"Ek startup ka LangChain prototype (Streamlit + RAG) 50,000 users ke production service me le jaana hai. Kya rakhoge, kya badloge?"*

Short walkthrough:
1. **Assess:** golden set banao (asli user sawal), current prototype ke metrics naapo: baseline. Bina numbers ke refactor nahi.
2. **Architecture:** Streamlit → FastAPI async service (L4-CH01) + alag frontend; auth + rate limit (L2-CH15).
3. **Core extract karo:** prompts, gates, citations, guardrails ko framework-free `core/` me; LangChain loaders/integrations adapters ke peeche rakh sakte ho agar kaam ke hain.
4. **Data layer:** in-memory store → persistent vector DB (pgvector/Qdrant, L3-CH02), ingestion pipeline alag job (queue), stable chunk IDs.
5. **Reliability:** pinned versions, retries/timeouts, fallback model, caching (L4-CH05).
6. **Observability:** tracing (LangSmith/Langfuse/OpenTelemetry; PII masking), per-stage latency, token cost (L4-CH06).
7. **Quality gate:** CI me eval (L4-CH04); framework upgrade sirf eval pass hone pe.
8. **Decision log:** ADR me likho kya rakha aur kyun.

---

## 🌍 Real Duniya me

- **Hackathons aur PoCs:** GCCs me bahut se GenAI PoCs LangChain/LlamaIndex pe 1-2 hafte me bante hain. Ye frameworks ka sabse achha use hai. 🏃
- **Production me "thin framework":** kai teams production me framework ko sirf integrations (loaders, vector store clients) ke liye rakhti hain, aur prompts, retrieval logic aur guardrails apne code me. Kuch teams provider SDK seedha use karti hain.
- **LangGraph for agents:** jahan agent workflows me state, branching, retries aur human-in-the-loop chahiye, wahan graph-based frameworks popular hain (L3-CH07 me banaoge).
- **Interview reality:** JDs me "LangChain/LlamaIndex experience" aksar likha hota hai. Tumhare paas dono ka hands-on + trade-offs ki samajh hai: ye combination kam logon ke paas hota hai. 💪

---

## 📚 Free Resources

- **LangChain Python docs:** search karein "LangChain Python docs" (LCEL/Runnables, retrievers, integrations) ⚠️ versions dhyan se
- **LlamaIndex docs:** search karein "LlamaIndex documentation" (Starter tutorial, Settings, query engines, node postprocessors)
- **LangGraph docs:** search karein "LangGraph documentation" (L3-CH07 ke liye)
- **DeepLearning.AI short courses:** LangChain aur LlamaIndex ke free short courses (deeplearning.ai pe search karein)
- **Hugging Face LLM Course:** https://huggingface.co/learn/llm-course
- **Claude developer docs:** https://platform.claude.com/docs (direct SDK, jo frameworks andar use karte hain)
- **"Ports and Adapters / Hexagonal Architecture"** (Alistair Cockburn ka original article; search karein)
- **pip-audit** (dependencies ke known vulnerabilities): search karein "pip-audit PyPA"

---

## ✅ Chapter Checklist

- [ ] Framework ke 5 fayde aur 5 nuksaan bina dekhe bata sakta hoon
- [ ] Plain Python mini-RAG (dependency injection ke saath) banaya
- [ ] LangChain: Document, splitter, embeddings, vector store, prompt, LCEL chain, `invoke/batch/stream`
- [ ] LlamaIndex: Settings, Document/Node, VectorStoreIndex, retriever, postprocessor, query engine, source_nodes, persist
- [ ] Dono frameworks ka exact/default prompt dekhna seekha
- [ ] Teen implementations ka comparison chalaya
- [ ] Ports and adapters + lock-in ke 6 niyam samjhe
- [ ] Boss Fight: Framework Faceoff + ADR GitHub pe

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════════════╗
   🎉  🦜 FRAMEWORK NAVIGATOR  UNLOCKED!  🎉
   +180 XP  ·  Chapter L3-CH04 complete
╚══════════════════════════════════════════════╝
```

```bash
python tracker/progress.py done L3-CH04
git add . && git commit -m "Complete L3-CH04: LangChain vs LlamaIndex" && git push
```

## ⏭️ Agle Chapter me...

Ab tak tumhara bot sirf **padhta aur bolta** hai. Lekin user poochhe "Mera order #4521 kahan hai?" to documents me jawab nahi milega: iske liye bot ko **database se poochhna** padega, ya "refund ticket bana do" bole to **kaam karna** padega! 🛠️ Agle chapter me Claude ko **tools** denge: wo khud decide karega kaunsa function kab chalana hai, aur tum seekhoge ise **surakshit** kaise rakhna hai. Tumhara Support Agent v1 aur JARVIS v1 wahin janm lenge! 🤖

👉 [L3-CH05: Function Calling aur Tool Use](ch05-function-calling-tool-use.md)
