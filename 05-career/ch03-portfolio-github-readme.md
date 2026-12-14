# 🖼️ C-CH03: Portfolio aur GitHub README

> ⏱️ **Time:** 2 din (2 ghante/din) · 🏅 **Badge:** 🖼️ Portfolio Pro · ⭐ **XP:** 2 × 20 + 100 = 140
> 🎯 **Is chapter ke baad tum kar paoge:** Aisa GitHub profile aur project READMEs banana jo recruiter 30 second me samajh le, live demo deploy karna, aur blog + open-source se apni "proof of work" story banana.
> 📌 **Pehle ye aana chahiye:** [C-CH02: Certifications](ch02-certifications.md) · [L1-CH08: Git aur GitHub](../01-level-1-foundation/ch08-git-aur-github.md) · Ideal time: [L2-CH16: PDF Q&A Bot](../02-level-2-ml-early-genai/ch16-boss-pdf-qa-bot-simple-rag.md) ke baad (Month 6)

---

## 🎬 Kahani: Zomato pe do restaurant

Raat ke 11 baje, bhookh lagi hai. 🍕 Zomato kholte ho. Do restaurant dikhte hain:

**Restaurant A:** Koi photo nahi. Menu me sirf "Food items available". Rating nahi. Address: "Near main road".

**Restaurant B:** Mast photos 📸, clear menu with prices, 4.3 ⭐ (2,000 reviews), "30 min delivery", aur "Bestseller: Paneer Tikka Pizza".

Order kahan se karoge? Obviously B. Bhale hi A ka khana zyada tasty ho! 😅

**Tumhara GitHub = tumhara Zomato listing.** Recruiter ya hiring manager ke paas har profile ke liye 30-60 second hote hain. Agar repo me sirf `main.py` aur `test2_final_FINAL.py` hai, README khaali hai, to tumhare 6 mahine ke kaam ki koi value nahi dikhegi.

Is chapter me hum tumhare kaam ki **photos, menu aur ratings** banayenge: profile README, project READMEs with demo GIF + architecture + eval numbers, aur live demo. 🚀

---

## 📅 Day 1: GitHub Profile ko "Shop Window" banao

### 📖 Samjho

#### 1. Recruiter tumhara GitHub kaise dekhta hai? (30-second scan)

Recruiter/hiring manager ka typical flow (ye general pattern hai, har koi alag hota hai):

1. **Profile page** (5 sec): naam, photo, bio, profile README ki pehli 3-4 lines. "Ye banda kya karta hai?"
2. **Pinned repos** (10 sec): 4-6 repos ke naam + 1-line description. "Kuch interesting hai?"
3. **Ek repo kholte hain** (15-30 sec): README ka upar wala hissa: demo GIF, problem, results.
4. **Contribution graph** (2 sec): consistent green squares = consistent kaam. 🟩

Iska matlab: **upar wali cheezein sabse important hain.** README ka pehla screen hi decide karta hai ki aage padhenge ya nahi.

#### 2. Profile README kya hota hai?

GitHub me ek special trick hai: agar tum ek **public repo** banao jiska naam **exactly tumhare username** jaisa ho (jaise username `priya-ai` → repo `priya-ai/priya-ai`), to uska `README.md` tumhare profile page pe sabse upar dikhta hai. Ye tumhara **digital visiting card** hai. 🪪

**Achhe profile README me kya ho:**

| Section | Kya likhna | Example |
|---|---|---|
| **Headline** | Role + specialty, 1 line | "GenAI Engineer · RAG, Agents, LLMOps · Python/FastAPI" |
| **2-3 line intro** | Kya banate ho + kya dhundh rahe ho | "Main production-ready RAG aur multi-agent systems banata hoon. GenAI Engineer roles (India) ke liye open." |
| **Featured projects** | 3-4 best projects, har ek 1 line + result number + link | "🏢 DocuMind: enterprise doc assistant, faithfulness 0.91, p95 2.4s" |
| **Tech stack** | Grouped list (badges optional) | LLM: Claude API, Hugging Face · RAG: Qdrant, Chroma · Ops: Docker, K8s, GitHub Actions |
| **Writing** | 2-3 blog posts ke links | "How I cut RAG latency by 40%" |
| **Contact** | LinkedIn, email | |

**Kya NAHI daalna:** 20 animated badges, "visitor counter", random quotes, 5 alag stats cards. Ye clutter hai. Recruiter ko **kaam** dekhna hai, decoration nahi. 🙅

#### 3. Pinned repos: apni "Bestseller" list

GitHub profile pe tum **6 tak repos pin** kar sakte ho. Rule: **quality > quantity**. 4 strong repos > 6 average.

**Is roadmap se kaunse 3-4 projects showcase karein:**

| Rank | Project | Roadmap chapter | Kyun strong hai |
|---|---|---|---|
| 🥇 | **Production Multi-Agent Platform** (Capstone) | [L4-CH14](../04-level-4-production-llmops/ch14-capstone-multi-agent-platform.md) | End-to-end: agents + RAG + Docker/K8s + CI/CD + observability + eval. Ye tumhara "hero" hai. |
| 🥈 | **Enterprise Document Assistant** | [L3-CH16](../03-level-3-genai-engineering/ch16-boss-enterprise-document-assistant.md) | Citations, reranking, eval, guardrails. GCC ka sabse common GenAI use case. |
| 🥉 | **Fine-tuned model (LoRA/QLoRA) + eval report** | [L3-CH09](../03-level-3-genai-engineering/ch09-fine-tuning-lora-qlora-peft.md) + [L3-CH11](../03-level-3-genai-engineering/ch11-evaluation-ragas-llm-judge.md) | Dikhata hai ki tum API call ke aage bhi jaante ho: training, before/after numbers. |
| 4️⃣ | **Advanced RAG / AI Security** (choose one) | [L4-CH10](../04-level-4-production-llmops/ch10-advanced-rag-hybrid-graphrag.md) ya [L4-CH09](../04-level-4-production-llmops/ch09-ai-security-prompt-injection-pii.md) | Depth signal: hybrid search/GraphRAG benchmark, ya red-teaming report. |

Month 6 me (jab ye chapter karoge) Capstone ready nahi hoga. Koi baat nahi! Abhi **PDF Q&A Bot** ([L2-CH16](../02-level-2-ml-early-genai/ch16-boss-pdf-qa-bot-simple-rag.md)) aur pehla chatbot ([L1-CH17](../01-level-1-foundation/ch17-pehla-ai-chatbot.md)) pin karo. Jaise naye projects bante jaayein, purane **replace** karte jao. Portfolio ek living cheez hai. 🌱

> 🌟 **Aur options chahiye?** [Signature Projects](../projects/SIGNATURE_PROJECTS.md) me 9 real-world projects hain (JARVIS, Chat With Your Documents, AI Data Analyst, AI Job Application Assistant, AI Customer Support Agent, ...), har ek v0 → v3 tak grow karta hai. Ek "personality" project chuno aur use pinned repos me jagah do: interview me sabse zyada baat usi pe hogi.

**Repo hygiene checklist (har pinned repo ke liye):**
- Repo naam clear: `enterprise-doc-assistant`, na ki `project3` ya `test-final`
- **Description** (repo ke upar 1 line) + **topics/tags** (`rag`, `llm`, `fastapi`, `langgraph`) bharo: GitHub search me dikhte ho
- `.gitignore` sahi: `.env`, `venv/`, `__pycache__/`, data dumps commit nahi
- **Koi API key commit nahi!** 🔑 Galti se ho gayi to key turant **revoke/rotate** karo; sirf commit delete karna kaafi nahi, history me rehti hai
- `requirements.txt` / `pyproject.toml` with versions
- `LICENSE` (MIT common hai) aur basic tests (`tests/` folder)
- `.env.example` file jisme variables ke naam ho, values nahi

#### 4. Contribution graph ka sach

Green squares dikhte achhe hain, lekin **fake commits** (roz README me ek space add karna) se kuch nahi milta: experienced reviewer commit history kholte hi samajh jaata hai. Is roadmap me tum roz `git push` karte ho, to graph naturally bharega. 🟩🟩🟩 Bas meaningful commit messages likho: `"Add reranker with bge model, MRR 0.62 -> 0.74"` >>> `"update"`.

### 🛠️ Karo

Apna profile README banao. GitHub pe naya public repo: naam = tumhara username. Usme `README.md`:

```markdown
# Hi, main Priya hoon 👋

**GenAI Engineer** · RAG · AI Agents · LLMOps · Python / FastAPI

Main LLM-powered apps banati hoon jo demo se aage, production tak jaayein:
retrieval with citations, tool-using agents, aur eval-driven development.
🔍 GenAI / AI Engineer roles (Bengaluru, Hyderabad, Pune, Remote) ke liye open.

## 🚀 Featured Projects
| Project | Kya karta hai | Result |
|---|---|---|
| [📄 PDF Q&A Bot](https://github.com/priya-ai/pdf-qa-bot) | PDF upload karo, citations ke saath answer pao | 50-question test set pe 84% correct |
| [💬 Chai Bot](https://github.com/priya-ai/chai-bot) | Memory wala terminal chatbot | Streaming responses |

## 🧰 Tech Stack
- **LLM:** Claude API, Hugging Face Transformers, sentence-transformers
- **RAG:** Chroma, FAISS, chunking + reranking
- **Backend:** Python, FastAPI, SQL, JWT auth
- **Tools:** Git, Linux, Docker (learning)

## ✍️ Writing
- [Maine apna pehla RAG bot kaise banaya (aur kya galat hua)](https://...)

## 📫 Connect
[LinkedIn](https://linkedin.com/in/...) · priya@example.com
```

⚠️ Upar ke links aur numbers **example** hain. Tum apne asli repos, asli numbers daalna. Jhoote numbers = interview me sabse pehle pakde jaoge. 🚨

### 🧪 Khud karo (Mission)

- [ ] Profile README repo banao aur upar ka template apne asli projects ke saath bharo. Profile page kholke dekho: kya 5 second me samajh aata hai tum kya karte ho?
- [ ] Apne saare repos me se 4 best pin karo. Har ek ka **description + 3-5 topics** set karo.
- [ ] Har pinned repo me check karo: `.env` commit to nahi hua? `git log --all -p | grep -i "api_key"` jaise search se history scan karo. Mila to key rotate karo! 🔑
- [ ] 🌶️ Kisi dost ko apna profile URL bhejo, 30 second ka timer lagao, phir pucho: "Main kya karta/karti hoon aur mera best project kaunsa hai?" Unka answer tumhare intention se match hua?

> 💡 **Pro tip:** Profile photo professional ho (simple background, chehra clear), aur GitHub, LinkedIn, resume teeno pe **same photo + same headline**. Consistency = trust. 🤝

✅ **Day 1 done?** → `python tracker/progress.py log C-CH03 1 "profile README + pinned repos"` 🔥

---

## 📅 Day 2: Killer Project README, Live Demo, Blog aur Open Source

### 📖 Samjho

#### 1. Project README ka golden template

Ek project README ko **movie trailer** samjho. 🎬 Pehle 10 second me hook (demo), phir story (problem → solution), phir proof (numbers), phir details (how to run).

**Order (upar se neeche):**

| # | Section | Kya likhna | Kyun |
|---|---|---|---|
| 1 | **Title + 1-line pitch** | "DocuMind: HR policies se citations ke saath answer dene wala assistant" | 2 second me samajh aaye |
| 2 | **Demo** | GIF (10-30 sec) ya video link + live demo link | "Dikhao, batao mat" |
| 3 | **Problem** | Kis user ka kaunsa dard? 2-3 lines | Business sense dikhta hai |
| 4 | **Architecture** | Diagram (Mermaid ya image) + 3-5 lines flow | System thinking dikhta hai |
| 5 | **Tech Stack** | Table: component → tool → kyun chuna | Decisions explain karna senior signal hai |
| 6 | **Results / Evaluation** | Numbers: accuracy, faithfulness, latency (p50/p95), cost per query, test set size | **Sabse important.** "It works" nahi, "kitna achha works" |
| 7 | **How to Run** | Copy-paste commands: clone → `.env` → `docker compose up` | Reviewer 5 min me chala sake |
| 8 | **Tradeoffs** | Kya choose kiya aur kya chhoda, kyun | Interview me yahi poocha jaata hai |
| 9 | **Learnings / Next steps** | 3-5 bullets: kya galat hua, kya seekha, aage kya | Growth mindset |

#### 2. Results section: numbers kaise likhein 📊

"Bot achha kaam karta hai" = zero value. Ye likho:

```markdown
## 📊 Results (golden test set: 60 questions, HR policy PDFs)
| Metric | Baseline (simple RAG) | Final (hybrid + rerank) |
|---|---|---|
| Answer correctness (LLM-as-judge, manually spot-checked) | 71% | 86% |
| Faithfulness (RAGAS) | 0.78 | 0.91 |
| Retrieval hit rate @5 | 0.74 | 0.90 |
| p95 latency | 3.8 s | 2.4 s |
| Cost per query | $0.006 | $0.004 |
```

Teen cheezein hamesha batao: **(1) kis data pe measure kiya** (test set size + source), **(2) kis metric se**, **(3) baseline se compare**. Ye sab tum [L3-CH11: Evaluation](../03-level-3-genai-engineering/ch11-evaluation-ragas-llm-judge.md) me seekhoge. Upar ke numbers sirf format dikhane ke liye example hain.

#### 3. Architecture diagram: Mermaid se, bina designer bane

GitHub README me **Mermaid** diagrams directly render hote hain. Code likho, diagram ban jaata hai:

````markdown
```mermaid
flowchart LR
    U[User] --> API[FastAPI]
    API --> G{Guardrails}
    G --> R[Retriever: hybrid search]
    R --> VDB[(Vector DB)]
    R --> RR[Reranker]
    RR --> LLM[Claude API]
    LLM --> API
    API --> OBS[Tracing / Logs]
```
````

Alternatives: draw.io / diagrams.net (free), Excalidraw (free, hand-drawn look). Image ko `docs/architecture.png` me save karke README me link karo.

#### 4. Demo GIF / video

- **GIF (10-30 sec):** README ke top pe. Tools: ScreenToGif (Windows, free), Kap (macOS), Peek (Linux). 5-10 MB se chhota rakho.
- **Video (1-3 min):** YouTube (unlisted bhi chalega) ya Loom. Flow: problem 15 sec → demo 60 sec → architecture 30 sec → results 15 sec.
- **Tip:** Demo me ek "tricky" question bhi dikhao jahan bot bolta hai "ye document me nahi hai" (hallucination control ka proof!). 🛡️

#### 5. Live demo: koi bhi click karke chala sake

| Platform | Kya hai | Kab use karein |
|---|---|---|
| **Hugging Face Spaces** | Gradio / Streamlit / Docker apps free CPU hardware pe host (free tier limits aur paid GPU options: verify karein) | ML/GenAI demos, AI community me visibility |
| **Streamlit Community Cloud** | GitHub repo se Streamlit app free deploy (limits verify karein) | Quick data/chat UIs |
| **Render / Railway / Fly.io** jaise PaaS | FastAPI backend deploy (free tiers badalte rehte hain: verify karein) | API demos |
| **Apna cloud (L4-CH07)** | AWS/Azure/GCP pe deploy | Capstone, "production" signal |

**Live demo ke 4 safety rules:** ⚠️
1. **API key code me nahi:** platform ke **Secrets** feature me rakho (HF Spaces aur Streamlit dono me secrets/settings option hai).
2. **Cost control:** rate limit lagao (L2-CH15 yaad hai?), `max_tokens` chhota rakho, practice ke liye sasta model, provider dashboard pe **spend limit/alert** set karo. 💸
3. **Sample data:** company/personal confidential documents kabhi upload mat karo. Public data use karo.
4. **Backup plan:** free apps "sleep" ho jaate hain. Isliye README me video link bhi rakho.

#### 6. Technical blog: "Proof of thinking" ✍️

Code dikhata hai tum **kya** kar sakte ho. Blog dikhata hai tum **kaise sochte** ho. 2-3 achhe posts kaafi hain.

**Kahan likhein:** Hashnode, dev.to, Medium, ya GitHub Pages pe apna blog. LinkedIn article bhi chalega.

**Achhe topics (is roadmap se):**
- "Maine RAG me chunk size 200 se 800 kiya: retrieval pe kya asar hua (numbers ke saath)"
- "LoRA se 1B model fine-tune kiya free GPU pe: kya kaam kiya, kya nahi"
- "Prompt injection se apne bot ko kaise bachaya: 10 attacks, 3 defenses"
- "Hybrid search vs pure vector search: mere dataset pe benchmark"

**Structure:** Problem → kya try kiya → numbers/graph → kya seekha → code link. 800-1500 words. Tutorial copy-paste mat karo; **apna experiment** likho. Wahi unique hai.

#### 7. Open source contribution: "Big league" signal 🌍

Kisi famous library me tumhara merged PR = "is bande ka code real-world review pass kar chuka hai".

**Shuruaat kaise karein (step by step):**
1. Jo library tum use karte ho, wahi chuno (LangChain, LlamaIndex, Hugging Face `transformers`/`datasets`, RAGAS, Chroma, FastAPI...).
2. `CONTRIBUTING.md` padho. Har project ke apne rules hain.
3. Issues me **`good first issue`** / **`help wanted`** / **`documentation`** labels filter karo.
4. Chhota shuru karo: docs typo, broken example fix, missing test, error message clear karna.
5. Issue pe comment karke batao ki tum kaam kar rahe ho, phir fork → branch → PR (L1-CH08 ka workflow).
6. Review comments ko politely address karo. Merge hone me hafte lag sakte hain: patience. 🧘

⚠️ "Hacktoberfest-style spam PRs" (sirf README me space add karna) mat karo. Maintainers ko pareshan karta hai aur tumhari reputation kharab hoti hai.

### 🛠️ Karo

Ek chhota **README checker** banao jo tumhare README ko golden template ke against check kare. `projects/career-plan/readme_check.py`:

```python
# 🔍 README Checker: recruiter ke 30 second ka test
import re
import sys

REQUIRED = ["problem", "demo", "architecture", "tech stack",
            "results", "how to run", "tradeoffs", "learnings"]

def check_readme(path):
    text = open(path, encoding="utf-8").read()
    headings = [h.lower() for h in re.findall(r"^#{2,3}\s+(.+)$", text, re.M)]
    score = 0
    for section in REQUIRED:
        found = any(section in h for h in headings)
        score += found
        print(f"[{'OK' if found else '--'}] {section}")
    # Results section me numbers hain? (%, ms, $ ya decimal)
    has_numbers = bool(re.search(r"\d+(\.\d+)?\s?(%|ms|s\b|\$)", text))
    print(f"[{'OK' if has_numbers else '--'}] results me numbers (%, ms, $)")
    has_media = bool(re.search(r"\.(gif|png|mp4)|youtu", text, re.I))
    print(f"[{'OK' if has_media else '--'}] demo GIF/image/video link")
    total = score + has_numbers + has_media
    print(f"Score: {total}/{len(REQUIRED) + 2}")

if __name__ == "__main__":
    check_readme(sys.argv[1] if len(sys.argv) > 1 else "README.md")
```

Test karne ke liye ek README jisme "Tradeoffs" aur "Learnings" sections nahi hain (Problem, Demo GIF, Architecture, Tech Stack, Results with "p95 latency 2.4 s", How to Run hain):

```bash
python projects/career-plan/readme_check.py projects/pdf-qa-bot/README.md
```

**Output:**
```
[OK] problem
[OK] demo
[OK] architecture
[OK] tech stack
[OK] results
[OK] how to run
[--] tradeoffs
[--] learnings
[OK] results me numbers (%, ms, $)
[OK] demo GIF/image/video link
Score: 8/10
```

Script ne pakad liya ki Tradeoffs aur Learnings missing hain. ✅ (Note: `True + 1 = 2` Python me chalta hai, isliye `score += found` se boolean gin rahe hain. 😉)

### 🧪 Khud karo (Mission)

- [ ] Apne PDF Q&A Bot (ya sabse achhe current project) ka README golden template me rewrite karo. Checker se **10/10** laao.
- [ ] README me ek **Mermaid architecture diagram** daalo aur GitHub pe render hota dekho.
- [ ] 20-30 second ka **demo GIF** record karke README ke top pe lagao.
- [ ] 🌶️ Project ko **Hugging Face Spaces ya Streamlit Community Cloud** pe deploy karo, API key **secrets** me rakh ke, aur provider dashboard pe spend limit set karke. Live link README me daalo.

> 💡 **Pro tip:** README me "Tradeoffs" section interview ka cheat code hai. Jo tum wahan likhoge ("Chroma chuna kyunki local + simple; scale pe Qdrant/pgvector sochenge"), interviewer wahi poochega, aur tum ready rahoge. 😎

✅ **Day 2 done?** → `python tracker/progress.py log C-CH03 2 "project README template + demo + checker"` 🔥

---

## 📝 Complete Revision Notes

**Recruiter ka 30-second scan:** Profile (headline/bio) → pinned repos (naam + description) → ek repo ka README top (demo, problem, results) → contribution graph.

**Profile README:**
- Repo naam = exactly tumhara username, public, `README.md`.
- Sections: headline · 2-3 line intro (+ "open to roles") · 3-4 featured projects with result numbers · grouped tech stack · writing links · contact.
- Clutter nahi: visitor counters, 20 badges, random quotes avoid.

**Showcase projects (is roadmap se):**

| Priority | Project | Chapter |
|---|---|---|
| 1 | Production Multi-Agent Platform (Capstone) | L4-CH14 |
| 2 | Enterprise Document Assistant | L3-CH16 |
| 3 | LoRA/QLoRA fine-tune + eval report | L3-CH09 + L3-CH11 |
| 4 | Advanced RAG benchmark ya AI security red-team | L4-CH10 / L4-CH09 |
| Early (Month 6) | PDF Q&A Bot, pehla chatbot | L2-CH16, L1-CH17 |

**Project README golden template (order):**
1. Title + 1-line pitch
2. Demo (GIF + video + live link)
3. Problem
4. Architecture (Mermaid/diagram)
5. Tech stack (tool + kyun)
6. Results (test set, metric, baseline vs final)
7. How to run (copy-paste)
8. Tradeoffs
9. Learnings / next steps

**Repo hygiene:** clear naam · description + topics · `.gitignore` · koi secret nahi (`.env.example` do) · pinned dependencies · LICENSE · tests.

**Live demo options:** Hugging Face Spaces, Streamlit Community Cloud, PaaS (free tiers verify karein), apna cloud. Rules: secrets me key, rate limit + spend alert, public data only, backup video.

**Blog:** 2-3 posts, apne experiments + numbers. Structure: problem → try → numbers → learning → code link.

**Open source:** jo library use karte ho → `CONTRIBUTING.md` → `good first issue`/docs → chhota PR → reviews politely handle.

**⚠️ Common galtiyan:**
- README khaali ya sirf "pip install -r requirements.txt".
- Results me numbers nahi, ya numbers bina test set/baseline ke.
- API key commit karna (aur sirf commit delete karke sochna ki safe hai; key rotate karo!).
- 15 tutorial-clone repos pin karna (sab ek jaise "chat with PDF").
- Live demo bina rate limit ke → kisi ne spam kiya → bill. 💸
- Fake/inflated numbers likhna: interview deep-dive me pakde jaoge.
- Spam PRs open source me.

**🔑 Yaad rakhne wali 5 baatein:**
1. README ka pehla screen = tumhara trailer: demo + problem + result.
2. Numbers with context (test set + metric + baseline) sabse bada differentiator hain.
3. 4 strong pinned repos > 6 average; naye projects se purane replace karo.
4. Live demo safe banao: secrets, rate limit, spend alert, backup video.
5. Blog = proof of thinking, open source PR = proof of real-world code quality.

---

## 🧠 Quiz Time

**Q1.** GitHub profile README kaise banta hai?
<details><summary>Answer dekho 👀</summary>

Ek public repo banao jiska naam exactly tumhare username jaisa ho, aur usme `README.md` daalo. Wo profile page pe sabse upar dikhta hai.
</details>

**Q2.** Project README ka sabse important section kaunsa hai GenAI roles ke liye, aur usme kaunsi 3 cheezein zaroori hain?
<details><summary>Answer dekho 👀</summary>

Results/Evaluation. Zaroori: (1) kis data/test set pe measure kiya, (2) kaunsa metric, (3) baseline se comparison.
</details>

**Q3.** 🐛 Bug dhundho: Karan ne galti se `.env` (API key ke saath) commit kar diya. Usne agla commit karke file delete kar di aur bola "ab safe hai". Sahi hai?
<details><summary>Answer dekho 👀</summary>

Nahi! Git history me purana commit abhi bhi hai, koi bhi dekh sakta hai. Key turant provider dashboard se **revoke/rotate** karo. Future ke liye `.env` ko `.gitignore` me daalo aur `.env.example` commit karo.
</details>

**Q4.** README checker me `score += found` kyun kaam karta hai jabki `found` boolean hai?
<details><summary>Answer dekho 👀</summary>

Python me `bool`, `int` ka subclass hai: `True == 1`, `False == 0`. Isliye boolean add karne se count ban jaata hai.
</details>

**Q5.** Live demo deploy karte waqt 2 cost-safety measures batao.
<details><summary>Answer dekho 👀</summary>

Koi bhi do: rate limiting, chhota `max_tokens`, sasta model, provider dashboard pe spend limit/alert, auth/"bring your own key".
</details>

**Q6.** Month 6 me tumhare paas Capstone nahi hai. Pinned repos me kya rakhoge?
<details><summary>Answer dekho 👀</summary>

Abhi ke best projects: PDF Q&A Bot (L2-CH16), pehla chatbot (L1-CH17), aur koi achha Level 2 project. Baad me Enterprise Doc Assistant aur Capstone aane pe replace karo.
</details>

**Q7.** Open source me pehla contribution kaise shuru karein?
<details><summary>Answer dekho 👀</summary>

Jo library use karte ho, uska `CONTRIBUTING.md` padho, `good first issue`/documentation labels wale issues dhundho, issue pe comment karo, phir fork → branch → chhota PR. Reviews politely address karo.
</details>

---

## 👾 Boss Fight: "Portfolio Launch Day" 🚀

**Mission:** Apna poora portfolio "launch-ready" banao: profile, 2 polished project READMEs, ek live demo aur ek blog post.

**Steps:**
1. Profile README final karo (Day 1 template).
2. 2 best projects ke README golden template me rewrite karo (checker se 10/10).
3. Dono me Mermaid architecture diagram + demo GIF.
4. Kam se kam 1 project live deploy karo (HF Spaces / Streamlit Community Cloud) with secrets + spend limit.
5. Ek blog post likho (800+ words) apne ek experiment pe, numbers ke saath. Profile README me link karo.
6. `projects/career-plan/portfolio-checklist.md` me sab links ek jagah rakho.

**Done ki pehchaan (acceptance criteria):**
- [ ] Profile README live hai, 4 repos pinned with description + topics
- [ ] 2 READMEs pe checker score 10/10
- [ ] 1 live demo link kaam kar raha hai (aur backup video link bhi)
- [ ] Kisi bhi repo ki history me secret nahi
- [ ] 1 blog post published
- [ ] Dost ka "30-second test" pass

**🌶️ Bonus:** Ek open-source PR open karo (docs fix bhi chalega) kisi library me jo tumne roadmap me use ki. Merge ho jaaye to profile README me "Contributions" section banao! 🏆

> Project ko `projects/career-plan/` me rakho, commit + push karo.

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| "Apne best project ke baare me batao." | 2-minute structure: problem → architecture → ek hard challenge → kaise solve kiya → result numbers → kya alag karte. (README ka hi verbal version!) |
| "Ye numbers kaise measure kiye?" | Test set (size, kaise banaya), metric (RAGAS faithfulness / LLM-as-judge with manual spot-check), baseline. Honest limitations bhi batao. |
| "Tumne X ki jagah Y kyun chuna?" (e.g. Chroma vs Qdrant) | Tradeoffs section se: requirement (scale, filtering, ops effort, cost) → choice → kab badloge. |
| "Agar 100x users aa jaayein to?" | Bottlenecks: LLM latency/cost (caching, batching, smaller model routing), vector DB scaling, async queues, autoscaling. [L4-CH05](../04-level-4-production-llmops/ch05-llmops-serving-caching-cost-latency.md) aur [L4-CH13](../04-level-4-production-llmops/ch13-genai-system-design-interviews.md) dekho. |
| "Project me tumhara contribution kya tha?" (team project) | "Maine" pe focus: kaunse components tumne banaye, kaunse decisions tumhare the. Team ka kaam apne naam mat karo. |
| "Koi open-source contribution?" | PR link + kya problem thi + maintainers ka feedback kya tha. Chhota PR bhi theek hai, honestly batao. |

---

## 🌍 Real Duniya me

- **Internal "README culture":** MNCs/GCCs me har service ka README/runbook hota hai: kaise chalana, kaise debug karna, owner kaun. Jo engineer achhe docs likhta hai, uski team me izzat hoti hai. Tumhari README skill pehle din se kaam aayegi.
- **Design docs:** Bade features se pehle engineers "design doc" likhte hain: problem, options, tradeoffs, decision. Tumhara README ka "Tradeoffs" section isi ki practice hai.
- **Hiring take-home assignments:** Bahut si companies GenAI roles ke liye take-home dete hain ("ek chhota RAG banao"). Jo candidate clean README + eval numbers + how-to-run deta hai, wo turant alag dikhta hai.

---

## 📚 Free Resources

- **GitHub Docs: Managing your profile README:** https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme
- **GitHub Docs: Pinning items to your profile:** docs.github.com pe "Pinning items to your profile" search karein
- **Mermaid docs:** https://mermaid.js.org/ (flowchart syntax)
- **GitHub Docs: Creating diagrams (Mermaid in Markdown):** docs.github.com pe "Creating diagrams" search karein
- **Hugging Face Spaces docs:** https://huggingface.co/docs/hub/spaces
- **Streamlit Community Cloud docs:** https://docs.streamlit.io/deploy/streamlit-community-cloud (verify karein, docs URLs badalte hain)
- **GitHub "good first issue" search:** https://github.com/topics/good-first-issue
- **Open Source Guides (GitHub):** https://opensource.guide/how-to-contribute/
- **Make a README:** https://www.makeareadme.com/

---

## ✅ Chapter Checklist

- [ ] Recruiter ka 30-second scan samjha
- [ ] Profile README live (headline, intro, featured projects with numbers, stack, contact)
- [ ] 4 repos pinned, description + topics ke saath
- [ ] Repo hygiene: no secrets, `.env.example`, `.gitignore`, dependencies, LICENSE
- [ ] Golden README template ke 9 sections yaad hain
- [ ] Results section me test set + metric + baseline
- [ ] Mermaid architecture diagram + demo GIF banaya
- [ ] Live demo safely deploy kiya (secrets, rate limit, spend alert)
- [ ] Blog aur open-source ka plan
- [ ] Boss Fight: Portfolio Launch Day complete

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  🖼️ PORTFOLIO PRO  UNLOCKED!  🎉
   +140 XP  ·  Chapter C-CH03 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done C-CH03
git add . && git commit -m "Complete C-CH03: Portfolio aur GitHub README" && git push
```

## ⏭️ Agle Chapter me...

Portfolio chamak raha hai. ✨ Lekin ek problem: recruiter tumhare GitHub tak pahunchega kaise? Pehle ek **ATS robot** 🤖 tumhara resume padhega, aur agar keywords match nahi hue to insaan tak pahunchega hi nahi! Agle chapter me: one-page ATS-friendly resume, killer bullet formula, LinkedIn jo recruiters ko khud bulaye, aur referral maangne ke messages jo sach me reply laate hain. 📨

👉 [C-CH04: Resume aur LinkedIn](ch04-resume-aur-linkedin.md)

> 📌 Month 6 me ho? To ab Level 3 shuru karo: 👉 [L3-CH01: RAG 1: Loading aur Chunking](../03-level-3-genai-engineering/ch01-rag-loading-chunking.md). C-CH04 Month 9 me (Level 3 Boss ke baad) karna hai.
