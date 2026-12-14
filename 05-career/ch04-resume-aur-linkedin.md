# 📝 C-CH04: Resume aur LinkedIn

> ⏱️ **Time:** 2 din (2 ghante/din) · 🏅 **Badge:** 📝 Profile Polisher · ⭐ **XP:** 2 × 20 + 100 = 140
> 🎯 **Is chapter ke baad tum kar paoge:** Ek one-page ATS-friendly GenAI resume likhna jiske bullets numbers bolte ho, LinkedIn profile ko recruiter-magnet banana, aur referrals ke liye aise messages bhejna jinka reply aaye.
> 📌 **Pehle ye aana chahiye:** [C-CH03: Portfolio aur GitHub README](ch03-portfolio-github-readme.md) · Ideal time: [L3-CH17: Level 3 Boss Checkpoint](../03-level-3-genai-engineering/ch17-level-3-boss-checkpoint.md) ke baad (Month 9)

---

## 🎬 Kahani: Shaadi ka biodata aur 6 second

Tumne kabhi rishte wala "biodata" dekha hai? 😄 Ek page, photo, height, padhai, naukri, "family values"... Aunty ji usse **6 second** me scan karti hain aur decide karti hain: "aage baat karo" ya "next".

Resume bhi yahi hai, bas ek twist ke saath: Aunty ji se pehle ek **robot** 🤖 padhta hai. Isko **ATS** (Applicant Tracking System) kehte hain. Badi companies me ek job pe hazaaron applications aati hain. ATS software resume ko padh ke structured data banata hai (naam, skills, experience), aur recruiters usme keywords se search/filter karte hain.

Matlab tumhara resume **do exams** pass karta hai:
1. 🤖 **Robot exam:** ATS tumhara resume sahi se padh paaya? Sahi keywords hain?
2. 👀 **Insaan exam:** Recruiter ne 6-10 second me "wow, interview lo" socha?

Aur phir aata hai **LinkedIn**: jahan recruiters khud tumhe dhundhte hain, agar tumhara profile sahi ho. 🧲

Is chapter me hum dono exams crack karenge, aur networking ka wo raaz bhi seekhenge jisse **referral** milta hai (MNCs me referral wali application ki shortlisting chances aksar kaafi zyada hoti hain). 🚀

---

## 📅 Day 1: ATS-friendly One-Page Resume

### 📖 Samjho

#### 1. ATS kaise kaam karta hai (simple version)

1. Tum resume upload karte ho (PDF/DOCX).
2. ATS **parser** text nikalta hai aur sections pehchanta hai: Contact, Experience, Education, Skills.
3. Recruiter JD ke keywords se search karta hai ("RAG", "LangChain", "AWS") ya ATS match score dikhata hai.
4. Top matches insaan tak jaate hain.

**ATS kahan fail hota hai (resume "kat" jaata hai):**
- Do-column layouts, text boxes, tables me skills: parser order gadbad kar deta hai.
- Images/icons me likhi info (skill bars ⭐⭐⭐, logos): robot padh hi nahi sakta.
- Header/footer me contact details: kuch parsers ignore karte hain.
- Fancy headings ("My Journey" instead of "Experience"): section pehchana nahi jaata.
- Scanned image PDF: text hi nahi hai!

**Safe format rules:** ✅
- **Single column**, standard font (Calibri, Arial, Garamond), 10-11 pt.
- **Standard headings:** Summary, Skills, Experience, Projects, Education, Certifications.
- **Text-based PDF** (Word/Google Docs se "Export as PDF"). Agar portal DOCX maange to DOCX do.
- **1 page** (fresher / <5 saal experience). Har line kamaayi hui ho.
- File naam: `Priya_Sharma_GenAI_Engineer_Resume.pdf`, na ki `resume_final_v3.pdf`.

#### 2. Indian resume ki purani aadatein: hatao! 🧹

Purane Indian formats me ye cheezein hoti thi. MNC/GCC resume me **mat daalo**:
- ❌ Photo, date of birth, father's name, marital status, religion, "Declaration: I hereby declare..."
- ❌ "Objective: To work in a challenging environment..." (generic line, koi nahi padhta)
- ❌ Hobbies jaise "listening to music" (agar unique aur relevant nahi)
- ❌ 10th/12th ke marks (fresher ho aur company specifically maange to hi)

Ye jagah projects aur numbers ko do. 📈

#### 3. One-page GenAI resume ka structure

| Section | Kya | Lines |
|---|---|---|
| **Header** | Naam · City · Phone · Email · LinkedIn · GitHub · Portfolio/blog | 2 |
| **Summary** | 2-3 lines: role + core skills + best result | 3 |
| **Skills** | Grouped: Languages · GenAI/LLM · ML · Backend · MLOps/Cloud · Databases | 5-6 |
| **Experience** | (Agar hai) Company, role, dates + 3-4 bullets har role | 6-12 |
| **Projects** | 3-4 projects, har ek: naam + tech + GitHub/demo link + 2-3 bullets | 10-14 |
| **Education** | Degree, college, year (CGPA optional) | 2 |
| **Certifications** | Exact official naam + year | 1-2 |

**Fresher / career switcher:** Projects ko Experience se **upar** rakho. Tumhara roadmap ka kaam hi tumhara experience hai.

**Experienced (non-AI) switcher:** Experience pehle, lekin bullets me jahan bhi automation/data/API/AI ka kaam tha, wo highlight karo. Projects section me roadmap ke GenAI projects.

#### 4. GenAI keyword list (ATS ke liye) 🔑

Sirf wahi keywords daalo jo tumne **sach me use kiye** hain. Interview me har keyword pe sawal aa sakta hai!

| Category | Keywords |
|---|---|
| **Core GenAI** | LLM, Generative AI, RAG (Retrieval-Augmented Generation), Prompt Engineering, AI Agents, Multi-Agent Systems, Function Calling / Tool Use, Embeddings, Semantic Search |
| **Frameworks** | LangChain, LangGraph, LlamaIndex, CrewAI, Hugging Face Transformers, PEFT, sentence-transformers |
| **Models / APIs** | Claude API (Anthropic), OpenAI API, Gemini API, open-source LLMs (Llama, Mistral, Qwen; jo use kiya ho) |
| **Vector DBs** | Vector Database, FAISS, Chroma, Qdrant, Pinecone, pgvector, Weaviate, Milvus |
| **Fine-tuning** | Fine-tuning, LoRA, QLoRA, PEFT, Quantization |
| **Evaluation & Safety** | LLM Evaluation, RAGAS, LLM-as-a-Judge, Golden Datasets, Guardrails, Prompt Injection, Responsible AI, Red-teaming |
| **ML / DL** | Python, PyTorch, scikit-learn, NumPy, Pandas, Transformers, NLP |
| **Backend** | FastAPI, REST APIs, Async, Streaming (SSE), JWT, SQL, PostgreSQL, Redis |
| **MLOps / LLMOps** | Docker, Kubernetes, CI/CD, GitHub Actions, LLMOps, Observability, OpenTelemetry, Caching, vLLM, MLflow |
| **Cloud** | AWS (Bedrock, SageMaker, Lambda), Azure (Azure OpenAI, Microsoft Foundry, AI Search), GCP (Vertex AI) |
| **Data** | Spark, Airflow, DVC, ETL |

**Tip:** Har JD alag hai. Apply karne se pehle JD ke top 8-10 keywords dekho aur resume me (sach ho to) same spelling me daalo: "LangGraph" (not "Lang graph"), "Kubernetes" (K8s bhi likh sakte ho brackets me).

#### 5. Bullet formula: Action + Tech + Measurable Impact 🎯

Har bullet ek mini-story hai:

> **[Strong action verb]** + **[kya banaya/kiya]** + **[kis tech se]** + **[result number]**

Google ke purane HR head Laszlo Bock ka famous **XYZ formula** bhi yahi hai: "Accomplished [X] as measured by [Y], by doing [Z]".

**Strong action verbs:** Built, Designed, Implemented, Reduced, Improved, Automated, Deployed, Fine-tuned, Evaluated, Optimized, Led, Migrated.
**Kamzor verbs (avoid):** Worked on, Helped with, Responsible for, Involved in, Learned.

**Good vs Bad examples:**

| ❌ Bad | ✅ Good |
|---|---|
| Worked on a chatbot using AI. | Built a RAG-based HR policy assistant (Python, FastAPI, Qdrant, Claude API) answering with citations; 86% answer correctness on a 60-question golden set. |
| Responsible for RAG pipeline. | Improved retrieval hit rate@5 from 0.74 to 0.90 by adding hybrid search (BM25 + embeddings) and a cross-encoder reranker. |
| Did fine-tuning of LLM. | Fine-tuned a 1B-parameter open model with QLoRA on 2K support tickets; raised intent-classification F1 from 0.71 to 0.84 on a held-out set. |
| Used Docker and Kubernetes. | Containerized a multi-agent platform with Docker and deployed on Kubernetes with HPA; CI/CD via GitHub Actions running eval gates on every PR. |
| Made the app faster. | Cut p95 latency from 3.8 s to 2.4 s and cost/query by ~30% using prompt caching and response streaming. |

⚠️ Upar ke numbers **examples** hain. Tumhare resume me sirf **tumhare measured numbers** jaayenge (tumhare README ke Results section se). Agar number nahi hai, to measure karo! Bina number ke bullet: kya scale tha (documents, users, test cases), kya automate hua, kitna time bacha.

**"Number kahan se laaun?" cheat list:**
- Eval: accuracy, F1, faithfulness, hit rate@k, MRR
- Performance: latency (p50/p95), throughput (req/s), tokens/sec
- Cost: $/query, tokens saved, % cost reduction
- Scale: documents indexed, test cases, users, PRs, uptime
- Process: time saved (hours/week), manual steps removed, deployment time

#### 6. Summary section kaise likhein

Formula: **[Role] + [core skills] + [best proof] + [kya dhundh rahe ho]**, 2-3 lines.

> GenAI Engineer with hands-on experience building production-style RAG and multi-agent systems in Python (FastAPI, LangGraph, Qdrant, Docker/Kubernetes). Built an enterprise document assistant with citations and eval-driven development (faithfulness 0.91 on golden set). Seeking GenAI/AI Engineer roles.

### 🛠️ Karo

**Step 1:** Ye one-page template Google Docs / Word me banao (single column!). `projects/career-plan/resume.md` me bhi plain-text copy rakho (version control ke liye):

```markdown
PRIYA SHARMA
Bengaluru, India · +91-XXXXXXXXXX · priya@example.com
linkedin.com/in/priya-ai · github.com/priya-ai · priya.hashnode.dev

SUMMARY
GenAI Engineer with hands-on experience building RAG and multi-agent systems in
Python (FastAPI, LangGraph, Qdrant, Docker/Kubernetes). <best result with number>.
Seeking GenAI / AI Engineer roles.

SKILLS
GenAI/LLM: RAG, AI Agents, LangGraph, LangChain, Prompt Engineering, Function Calling
Models/APIs: Claude API, Hugging Face Transformers, sentence-transformers
Fine-tuning & Eval: LoRA, QLoRA, PEFT, RAGAS, LLM-as-a-Judge, Guardrails
ML: Python, PyTorch, scikit-learn, NumPy, Pandas
Backend & Data: FastAPI, REST, Async, SQL, PostgreSQL, Redis, Vector DBs (Qdrant, Chroma)
MLOps & Cloud: Docker, Kubernetes, GitHub Actions, OpenTelemetry, <your cloud>

PROJECTS
Production Multi-Agent Platform | LangGraph, FastAPI, Docker, Kubernetes | <GitHub> | <Demo>
- <Action + what + tech + number>
- <Action + what + tech + number>
Enterprise Document Assistant | RAG, Qdrant, Reranker, RAGAS | <GitHub> | <Demo>
- <...>
QLoRA Fine-tuning + Eval Report | PyTorch, PEFT, Hugging Face | <GitHub>
- <...>

EXPERIENCE (agar hai)
<Role>, <Company> | <Mon YYYY> - <Mon YYYY>
- <...>

EDUCATION
B.Tech, Computer Science, <College> | <Year>

CERTIFICATIONS
<Exact official name> (<Year>) · <verification link>
```

**Step 2:** Apna **ATS keyword checker** banao. `projects/career-plan/ats_match.py`:

```python
# 🤖 Mini ATS: JD ke keywords resume me hain ya nahi?
import re

KEYWORDS = ["python", "rag", "llm", "langchain", "langgraph", "vector database",
            "fine-tuning", "lora", "evaluation", "fastapi", "docker",
            "kubernetes", "aws bedrock", "azure openai", "prompt engineering"]

def normalize(text):
    return re.sub(r"[^a-z0-9+#.\- ]", " ", text.lower())

def ats_report(jd, resume):
    jd_n, cv_n = normalize(jd), normalize(resume)
    wanted = [k for k in KEYWORDS if k in jd_n]          # JD me kya maanga hai
    found = [k for k in wanted if k in cv_n]
    missing = [k for k in wanted if k not in cv_n]
    pct = round(100 * len(found) / len(wanted)) if wanted else 0
    return pct, found, missing

jd = """GenAI Engineer: Python, LLM, RAG, LangGraph, vector database,
evaluation, FastAPI, Docker, Kubernetes, AWS Bedrock experience preferred."""
resume = """Built RAG assistant in Python with LangChain + Qdrant vector database;
LLM evaluation with RAGAS; served via FastAPI in Docker."""

pct, found, missing = ats_report(jd, resume)
print(f"Match: {pct}%")
print("Found  :", ", ".join(found))
print("Missing:", ", ".join(missing))
```

**Output:**
```
Match: 70%
Found  : python, rag, llm, vector database, evaluation, fastapi, docker
Missing: langgraph, kubernetes, aws bedrock
```

Ab decision: "LangGraph" aur "Kubernetes" maine Level 3/4 me **sach me use kiya hai** → resume me add karo. "AWS Bedrock" use nahi kiya → **mat daalo**; ya pehle [L4-CH07](../04-level-4-production-llmops/ch07-cloud-ai-services.md) me ek chhota demo banao, phir daalo. ✅

> 🐛 **Bug dhundho:** Is script me `"rag" in text` substring check hai. Agar resume me sirf "storage" likha ho (RAG nahi), tab bhi "rag" **found** aayega! 😱 (`sto-rag-e`). Fix: word boundary regex use karo: `re.search(rf"\b{re.escape(k)}\b", cv_n)`. Asli ATS bhi alag-alag tareeke se match karte hain, isliye exact keywords sahi spelling me likhna safe hai.

### 🧪 Khud karo (Mission)

- [ ] Template me apna resume bharo. Har project ke liye 2-3 bullets **formula** se likho (numbers README ke Results se).
- [ ] 3 real JDs lo, `ats_match.py` me daalo (bug fix karke!), aur har JD ke liye missing keywords ki list banao. Sirf sach wale add karo.
- [ ] Apne resume ki PDF ko kisi text editor me copy-paste karo (Ctrl+A, Ctrl+C se). Agar text ulta-pulta aaya ya missing hai to ATS bhi gadbad padhega: format simple karo.
- [ ] 🌶️ "Bad → Good" exercise: apne 5 sabse kamzor bullets lo aur formula se rewrite karo. Pehle aur baad dono ek senior/dost ko dikhao: kaunsa zyada impressive laga?

> 💡 **Pro tip:** Ek **master resume** (2-3 pages, saare projects/bullets) rakho, aur har application ke liye usme se **1-page tailored version** banao. 10 minute ki tailoring >>> 100 same-resume applications. 🎯

✅ **Day 1 done?** → `python tracker/progress.py log C-CH04 1 "ATS resume + bullet formula + keyword checker"` 🔥

---

## 📅 Day 2: LinkedIn, Learning in Public, Networking aur Referrals

### 📖 Samjho

#### 1. LinkedIn = 24x7 chalne wala resume 🧲

Recruiters LinkedIn pe keywords se search karte hain (jaise "GenAI Engineer LangGraph Bengaluru"). Tumhara profile tab dikhega jab headline, About, skills aur experience me wahi words honge.

**Profile ke parts aur kya likhna:**

| Part | Kya karna | Example |
|---|---|---|
| **Photo** | Clear chehra, simple background, smile 🙂 | (GitHub/resume wali same photo) |
| **Banner** | Simple: naam + "GenAI Engineer · RAG · Agents" ya apne architecture diagram ki image | |
| **Headline** (~220 characters limit, verify karein) | Role + keywords + proof. "Student" ya "Aspiring" se shuru mat karo | `GenAI Engineer · RAG, AI Agents (LangGraph), LLMOps · Python, FastAPI, Docker/K8s · Built enterprise doc assistant with citations` |
| **About** | 4 chhote paragraphs (neeche template) | |
| **Featured** | 3-4 items: best project (GitHub/demo), blog post, demo video, resume (optional) | |
| **Experience** | Job ho to bullets (resume jaise). Fresher: "Projects" section use karo | |
| **Skills** | Top 5-10 relevant skills pin karo (RAG, LangChain, PyTorch, FastAPI, Docker...) | |
| **Certifications** | Exact naam + credential link | |
| **Open to Work** | Job titles + locations set karo. Recruiters-only visibility ka option bhi hota hai (verify karein) | |
| **Custom URL** | `linkedin.com/in/priya-ai` (random numbers hatao) | |

**"Aspiring" kyun nahi?** "Aspiring AI Engineer" = "main abhi tak nahi hoon". Agar tumne RAG system, agents, deployment sab banaya hai, to tum **GenAI Engineer** ho (bas abhi job nahi hai). Confident framing, lekin jhooth nahi: experience section me honestly "Projects" likho, fake company nahi.

#### 2. About section template

```text
Para 1 (Hook): Main LLM-powered systems banata/banati hoon jo demo se aage
production tak jaayein: RAG with citations, tool-using agents, eval-driven development.

Para 2 (Proof): Recent projects:
• Enterprise Document Assistant: hybrid search + reranking, <metric>
• Multi-Agent Platform: LangGraph + FastAPI on Kubernetes, CI eval gates
• QLoRA fine-tune: <before -> after metric>

Para 3 (Stack): Python · LangGraph · LangChain · Hugging Face · Qdrant · FastAPI ·
Docker · Kubernetes · <cloud> · RAGAS

Para 4 (CTA): GenAI / AI Engineer roles ke liye open (Bengaluru/Hyderabad/Pune/Remote).
Projects: github.com/... · Email: ...
```

(Profile English me likho: recruiters English me search karte hain. Upar Hinglish sirf samjhane ke liye hai. 😉)

#### 3. Learning in Public: posts jo kaam karein 📣

**Learning in public** = jo seekh/bana rahe ho, uske baare me chhote posts share karna. Fayde: recruiters tumhe dekhte hain, log connect karte hain, aur likhne se tumhari khud ki samajh pakki hoti hai.

**Cadence:** Hafte me 1-2 posts. Month 6 se shuru karo (C-CH01 plan yaad hai?). Consistency > virality.

**Post formats jo achhe chalte hain:**

| Format | Example hook |
|---|---|
| **Build log** | "Is hafte maine apne RAG bot me reranker add kiya. Hit rate 0.74 → 0.90. Ye 3 cheezein seekhi 👇" |
| **Mistake / lesson** | "Mera agent infinite loop me phans gaya aur 10 minute me 2,000 API calls kar di. Kya galat hua aur fix kya tha:" |
| **Explainer** | "LoRA ko 5 lines me samjho (chai ki recipe analogy ke saath) ☕" |
| **Comparison / benchmark** | "Chunk size 256 vs 512 vs 1024: mere 50-question test set pe results" |
| **Demo video** | 30-60 sec screen recording + 3 bullet summary + GitHub link |

**Post structure:** Hook (1 line) → context (2-3 lines) → 3-5 bullets (kya kiya / numbers / lesson) → link (GitHub/blog) → ek sawal ("Aap chunking kaise karte ho?").

⚠️ **Mat karo:** Har course certificate ka post ("Happy to share I completed..."), copy-paste AI-generated generic posts, kisi company ka confidential data/screenshot, "Agree?" engagement bait.

#### 4. Networking: referral ka raaz 🤝

MNCs/GCCs me bahut si companies ke paas **employee referral program** hota hai: employee apne portal se candidate refer karta hai (aur aksar use referral bonus milta hai; policy company-wise alag). Referred resume ko recruiter zyada dhyan se dekhta hai.

**Network kahan banayein:**
- **Alumni:** LinkedIn pe apne college ka page → "Alumni" tab → company/role se filter. Alumni sabse zyada reply karte hain. 🎓
- **Meetups/communities:** Google Developer Groups (GDG), AWS User Groups, PyData, Hugging Face / local AI meetups, hackathons. Bengaluru/Hyderabad/Pune me regular events hote hain (Meetup.com, LinkedIn events pe search karein).
- **Online:** Open-source projects ke Discord/Slack, LinkedIn pe engineers ke posts pe **meaningful comments** (sirf "Great post!" nahi).
- **Ex-colleagues / seniors / dost ke dost.**

**Referral ka sahi tareeka (5 steps):**
1. Company + **specific job ID/link** dhundho (generic "kuch bhi ho to refer karo" mat bolo).
2. Wahan kaam karne wale 3-5 log dhundho (alumni pehle, same team best).
3. **Personalized** connection request/message bhejo (template neeche).
4. Reply aaye to: job link + resume PDF + 3-line summary bhejo, taaki unka kaam 2 minute ka ho.
5. Thank you bolo aur outcome batao (select ho ya na ho). Rishta lamba chalta hai. 🙏

**Golden rule:** Pehle **value do**, phir maango. Unke post pe soch-samajh ke comment, unke open-source project me help, ya simply unke kaam ki genuine tareef.

### 🛠️ Karo

Ye templates `projects/career-plan/outreach-templates.md` me save karo aur apne hisaab se edit karo. Chhote rakho: connection request notes me character limit hoti hai (lagbhag 200-300; free accounts pe personalized notes ki monthly limit bhi ho sakti hai; verify karein).

**Template 1: Alumni referral (connection note)**
```text
Hi Rahul, I'm a fellow <College> grad building GenAI systems (RAG, agents).
Saw <Company> is hiring for GenAI Engineer (Job ID 12345). Would love 2 mins of
your advice on the team. Thanks!
```

**Template 2: Referral request (after they accept)**
```text
Thanks for connecting, Rahul! Quick context: I've built an enterprise document
assistant (hybrid RAG + reranking, faithfulness 0.91 on a 60-question eval set)
and a multi-agent platform on Kubernetes. GitHub: <link>

I'm applying for GenAI Engineer (Job ID 12345): <job link>. If you feel my profile
fits, would you be open to referring me? Resume attached. Happy to share anything
else. Totally fine if not possible. Thanks a lot!
```

**Template 3: Recruiter outreach**
```text
Hi Ananya, I noticed you hire for AI roles at <Company>. I'm a GenAI Engineer
(RAG, LangGraph agents, FastAPI, Docker/K8s). Applied for <Role, Job ID>.
Portfolio: <link>. Would be glad to connect if there's a fit. Thanks!
```

**Template 4: Informational chat (no job ask)**
```text
Hi Neha, loved your post on evaluating RAG with golden datasets. I tried a
similar setup in my project and saw <one specific finding>. Would you be open to
a 15-min chat about how your team runs evals in production? Happy to work around
your schedule.
```

**Template 5: Follow-up (5-7 din baad, sirf ek baar)**
```text
Hi Rahul, just bumping this in case it got buried. Completely understand if
you're busy. Thanks either way!
```

### 🧪 Khud karo (Mission)

- [ ] LinkedIn update karo: headline, About (template se), custom URL, top skills, Featured me 3 items (best project, demo video, blog).
- [ ] **Open to Work** set karo: 3-4 job titles (GenAI Engineer, AI Engineer, LLM Engineer, ML Engineer) + locations.
- [ ] Apna pehla **build-log post** likho (structure follow karke) apne Enterprise Document Assistant pe, numbers + GitHub link ke saath. 📣
- [ ] 🌶️ 5 alumni/engineers dhundho jo tumhari target companies me GenAI pe kaam karte hain. Unke recent post pe meaningful comment karo, phir personalized connection request bhejo (Template 1/4). Ek tracker sheet banao: naam, company, date, status.

> 💡 **Pro tip:** Networking ka 80% kaam **reply aane se pehle** hota hai: profile achha ho, GitHub achha ho, post history ho. Jab koi tumhara message dekh ke profile kholta hai, use 5 second me "haan, ye genuine hai" lagna chahiye. ✨

✅ **Day 2 done?** → `python tracker/progress.py log C-CH04 2 "LinkedIn + first post + outreach templates"` 🔥

---

## 📝 Complete Revision Notes

**ATS (Applicant Tracking System):** Resume ko parse karke structured data banata hai; recruiters keywords se search/filter karte hain. Do exams: robot (parse + keywords) aur insaan (6-10 sec impression).

**ATS-safe format:** single column · standard font 10-11pt · standard headings · text-based PDF (ya DOCX agar maange) · 1 page · no tables/images/icons/skill bars · contact info body me (header/footer me nahi) · clear file naam.

**Hatao (Indian old-style):** photo, DOB, father's name, marital status, religion, declaration, generic objective, irrelevant hobbies.

**Resume structure:** Header → Summary (2-3 lines) → Skills (grouped) → Projects (fresher: Experience se upar) → Experience → Education → Certifications.

**Bullet formula:** **Action verb + kya + tech + measurable result**. (XYZ: Accomplished X, measured by Y, by doing Z.)

| ❌ | ✅ |
|---|---|
| Worked on chatbot | Built RAG assistant (FastAPI, Qdrant, Claude API) with citations; 86% correctness on 60-Q golden set |
| Made app faster | Cut p95 latency 3.8 s → 2.4 s via caching + streaming |

**Number sources:** eval metrics (accuracy, F1, faithfulness, hit@k) · latency p50/p95 · cost/query · scale (docs, users, tests) · time saved.

**Keywords (sirf sach wale):** LLM, RAG, Prompt Engineering, AI Agents, LangChain, LangGraph, LlamaIndex, Vector DB (FAISS/Chroma/Qdrant/pgvector), Fine-tuning, LoRA/QLoRA/PEFT, Evaluation (RAGAS, LLM-as-a-Judge), Guardrails, PyTorch, Hugging Face, FastAPI, Docker, Kubernetes, CI/CD, LLMOps, Observability, AWS Bedrock / Azure OpenAI / Microsoft Foundry / Vertex AI.

**LinkedIn checklist:** photo · banner · keyword headline (no "Aspiring") · 4-para About (hook, proof, stack, CTA) · Featured (project, demo, blog) · top skills · certs with link · Open to Work · custom URL.

**Learning in public:** 1-2 posts/hafta · formats: build log, mistake/lesson, explainer, benchmark, demo video · structure: hook → context → bullets with numbers → link → question.

**Referral 5 steps:** specific job ID → 3-5 insiders (alumni first) → personalized note → job link + resume + 3-line summary → thank you + update.

**⚠️ Common galtiyan:**
- Two-column Canva resume with skill bars (ATS gadbad padhta hai).
- Har job ke liye same resume, zero tailoring.
- Jo tool use nahi kiya wo keyword daalna (interview me pakde jaoge).
- "Responsible for / Worked on" wale bullets, koi number nahi.
- 2-3 page fresher resume.
- LinkedIn headline: "Student at XYZ College | Aspiring AI Engineer".
- Bina context ke "Sir please refer me" message; ya job ID na dena.
- Ek din me 50 log ko same copy-paste message (spam lagta hai).
- Follow-up pe follow-up pe follow-up. (Ek follow-up kaafi hai.)

**🔑 Yaad rakhne wali 5 baatein:**
1. Resume do exams deta hai: robot (format + keywords) aur insaan (numbers + clarity).
2. Har bullet = Action + Tech + Number. Number nahi hai? Measure karo.
3. Sirf sach wale keywords; har keyword pe interview sawal ke liye ready raho.
4. LinkedIn headline me role + keywords + proof; "Aspiring" nahi.
5. Referral: specific job ID + personalized message + kaam asaan banao + pehle value do.

---

## 🧠 Quiz Time

**Q1.** ATS kya hai aur do-column resume usme kyun problem kar sakta hai?
<details><summary>Answer dekho 👀</summary>

Applicant Tracking System: resume parse karke text/sections nikalta hai aur recruiters keywords se filter karte hain. Do-column/tables/text boxes me parser text ka order gadbad kar sakta hai, sections galat pehchan sakta hai.
</details>

**Q2.** Is bullet ko formula se improve karo: "Worked on fine-tuning LLM for my project."
<details><summary>Answer dekho 👀</summary>

Example: "Fine-tuned a 1B-parameter open model with QLoRA (PEFT, Hugging Face) on 2K support tickets; improved intent F1 from 0.71 to 0.84 on a held-out set." (Numbers tumhare apne measured hone chahiye.)
</details>

**Q3.** 🐛 Bug dhundho: `ats_match.py` me resume me "storage" word hai, "RAG" nahi. Phir bhi "rag" found kyun aaya? Fix?
<details><summary>Answer dekho 👀</summary>

`k in text` substring match karta hai, aur "sto**rag**e" me "rag" hai. Fix: word-boundary regex: `re.search(rf"\b{re.escape(k)}\b", cv_n)`.
</details>

**Q4.** JD me "AWS Bedrock" hai, tumne kabhi use nahi kiya. Resume me daaloge?
<details><summary>Answer dekho 👀</summary>

Nahi. Jhootha keyword interview me pakda jaayega. Ya to chhota hands-on demo bana ke sach banao (L4-CH07), ya skip karo aur related sach wala skill (jaise "Claude API", "Azure OpenAI") highlight karo.
</details>

**Q5.** LinkedIn headline "Aspiring AI Engineer | Student" me kya problem hai?
<details><summary>Answer dekho 👀</summary>

Koi keyword nahi (RAG, LangGraph, FastAPI...), koi proof nahi, aur "Aspiring" kamzor framing hai. Better: "GenAI Engineer · RAG, AI Agents (LangGraph), LLMOps · Python, FastAPI, Docker/K8s · <best project>".
</details>

**Q6.** Referral maangte waqt kaunsi 3 cheezein bhejni chahiye taaki employee ka kaam asaan ho?
<details><summary>Answer dekho 👀</summary>

Specific job link/ID, resume PDF, aur 2-3 line summary (tum kaun ho + best project with number).
</details>

**Q7.** Indian resume me kaunsi 3 cheezein MNC/GCC applications ke liye hata deni chahiye?
<details><summary>Answer dekho 👀</summary>

Koi bhi 3: photo, date of birth, father's name, marital status, religion, declaration, generic objective.
</details>

**Q8.** Learning-in-public post ka achha structure kya hai?
<details><summary>Answer dekho 👀</summary>

Hook (1 line) → context (2-3 lines) → 3-5 bullets (kya kiya, numbers, lesson) → GitHub/blog link → ek sawal audience se.
</details>

---

## 👾 Boss Fight: "Application-Ready Kit" 🎒

**Mission:** Ek complete job-application kit banao: tailored resume, optimized LinkedIn, pehla post, aur referral pipeline shuru.

**Steps:**
1. **Master resume** (saare bullets) + **1-page tailored resume** ek real JD ke liye.
2. `ats_match.py` ka bug fix karo (word boundary), KEYWORDS list ko apne 20 JDs (C-CH02 research) se extend karo, aur tailored resume pe **80%+ match** laao (sirf sach wale keywords se).
3. LinkedIn: headline, About, Featured, skills, Open to Work, custom URL.
4. 1 build-log post publish karo.
5. `projects/career-plan/referral-tracker.csv` banao: `name,company,role,job_id,date_contacted,status,next_step`. 5 entries bharo.

**Done ki pehchaan (acceptance criteria):**
- [ ] Resume 1 page, single column, text-based PDF (copy-paste test pass)
- [ ] Har project ke 2-3 bullets formula me, har bullet me number ya scale
- [ ] ATS checker (fixed) pe 80%+ match, koi jhootha keyword nahi
- [ ] LinkedIn ke saare 9 parts complete
- [ ] 1 post live, 5 outreach messages sent
- [ ] Sab files commit (resume ki personal details/phone number public repo me mat daalo! 🔒 Private repo ya placeholder use karo)

**🌶️ Bonus:** `ats_match.py` ko extend karo: JD file aur resume file command-line se lo (`sys.argv`), aur missing keywords ke liye suggest karo ki roadmap ke kis chapter me wo skill cover hai (ek chhota dict `{"kubernetes": "L4-CH03", ...}`).

> Project ko `projects/career-plan/` me rakho, commit + push karo.

---

## 💼 Interview Corner

Resume ki har line pe sawal aa sakta hai. Inke liye ready raho:

| Sawal | Short answer (kaise approach karein) |
|---|---|
| "Walk me through your resume." | 60-90 sec: kaun ho → kya seekha/kiya (journey) → 2 best projects with numbers → ye role kyun. Resume line-by-line mat padho. |
| "Ye 86% correctness kaise measure kiya?" | Golden set kaise bana (size, source), metric (LLM-as-judge + manual spot check), baseline, limitations. Agar answer nahi pata to wo number resume me nahi hona chahiye tha! |
| "Resume me LangGraph likha hai. State kaise manage karte ho?" | Har keyword ka 2-minute explanation ready rakho: kya hai, kyun use kiya, ek problem jo aayi. |
| "Aapka LinkedIn post dekha, X pe aapki raay?" | Apne posts dobara padh ke jao. Interviewers check karte hain. |
| "Kyun switch kar rahe ho / gap kyun hai?" | Positive + proof: "GenAI me shift ke liye structured prep ki; ye projects bane." |
| "Aapko kisne refer kiya, unhe kaise jaante ho?" | Honest: alumni / meetup / online. Fake closeness mat dikhao. |

---

## 🌍 Real Duniya me

- **ATS tools:** Badi companies Workday, Greenhouse, Lever, SuccessFactors, iCIMS jaise ATS use karti hain (company-wise alag). Isliye simple format universally safe hai.
- **Referral programs:** Bahut si MNCs/GCCs ke internal portals pe employees referral submit karte hain aur successful hire pe bonus milta hai (amount/policy company-wise; verify karein). Isliye log genuinely achhe candidates refer karne ko tayyar rehte hain, bas tumhe kaam asaan banana hai.
- **Recruiter sourcing:** GCC talent teams LinkedIn Recruiter jaise tools se keyword + location + "Open to Work" filters lagate hain. Tumhara headline/skills/location sahi hai to tum search me aate ho.
- **Employer branding se ulta:** Companies bhi apne engineers ke technical posts aur talks promote karti hain. Jo engineer public me achha likhta hai, uski internal visibility bhi badhti hai. 📈

---

## 📚 Free Resources

- **Tech Interview Handbook: Resume section** (free, open-source): https://www.techinterviewhandbook.org/resume/
- **Google's XYZ resume formula:** Laszlo Bock ka resume advice, "Laszlo Bock XYZ formula" search karein
- **LinkedIn Help: profile optimization aur Open to Work** (official help center pe search karein)
- **Harvard Office of Career Services resume guides** (action verbs list): "Harvard resume action verbs" search karein
- **Meetup.com** aur **GDG (Google Developer Groups)** pe local AI/ML events: https://gdg.community.dev/

---

## ✅ Chapter Checklist

- [ ] ATS kaise kaam karta hai aur kahan fail hota hai samjha
- [ ] One-page single-column resume ready (text-based PDF)
- [ ] Old-style Indian items hataye (photo, DOB, declaration...)
- [ ] Har bullet: Action + Tech + Number
- [ ] GenAI keyword list se sirf sach wale keywords
- [ ] `ats_match.py` banaya + substring bug samjha aur fix kiya
- [ ] LinkedIn: headline, About, Featured, skills, Open to Work, custom URL
- [ ] Pehla learning-in-public post
- [ ] 5 outreach templates + referral tracker
- [ ] Boss Fight: Application-Ready Kit complete

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  📝 PROFILE POLISHER  UNLOCKED!  🎉
   +140 XP  ·  Chapter C-CH04 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done C-CH04
git add . && git commit -m "Complete C-CH04: Resume aur LinkedIn" && git push
```

## ⏭️ Agle Chapter me...

Resume shortlist ho gaya, recruiter ka call aaya: "Next week aapka interview hai, 5 rounds honge." 😰 Kaunse rounds? DSA? System design? "Tell me about yourself"? Aur jab offer aayega to **CTC ka asli matlab** kya hai, "fixed" vs "variable" vs "RSU", aur negotiate kaise karein bina offer khoye? 💰 Final chapter me: interview strategy + salary negotiation!

👉 [C-CH05: Interview Strategy aur Salary Negotiation](ch05-interview-strategy-salary-negotiation.md)

> 📌 Month 9 me ho? To ab Level 4 shuru karo: 👉 [L4-CH01: Async FastAPI Streaming Queues](../04-level-4-production-llmops/ch01-async-fastapi-streaming-queues.md). C-CH05 Month 10 me (L4-CH04 ke baad) karna hai.
