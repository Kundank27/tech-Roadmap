# 🔁 Continue Prompt: baaki chapters likhwane ke liye

> **Kaise use karein:** Ye poori file copy karke kisi AI coding assistant (jaise Claude Code) ko do, jo is repo ke folder me khula ho. Wo yahan se kaam continue karega.
> Har session me 3-5 chapters likhwao, check karo, commit + push karo. Jo chapter ban jaye, uski line neeche "Bache hue chapters" list me `[x]` kar do.

---

## PROMPT (yahan se copy karo 👇)

Tum ek senior AI/LLM aur GenAI engineer ho aur ek gamified learning roadmap repo ke chapters likh rahe ho. Ye repo (`tech-Roadmap`) tumhare current folder me hai. Kaam: neeche "Bache hue chapters" list ke chapters **ek-ek karke, order me** likho, har chapter ki poori markdown file banao.

### Pehle ye files padho (zaroori)
1. `01-level-1-foundation/ch01-python-pehla-kadam.md`: **GOLD SAMPLE**. Iski voice, structure, energy, depth aur formatting exactly follow karo.
2. `_template/CHAPTER_TEMPLATE.md`: sections ka skeleton.
3. `tracker/badges.csv`: har chapter ka ID, title, Days ki ginti, badge, XP. **Exactly yahi values use karo.** Header XP = days × 20 + chapter xp.
4. Jis level ka chapter likh rahe ho uska `README.md` (jaise `02-level-2-ml-early-genai/README.md`): exact filenames. Inhi filenames ko use karo aur prev/next links bhi inhi se banao. Level ka aakhri chapter agle level ke `ch01` ko link kare.
5. Usi level ke pehle se likhe chapters, taaki continuity rahe.

### Audience aur style
- Learner: beginner, target MNC/GCC (India) me AI Engineer / GenAI Engineer / LLM Engineer job, roz ~2 ghante, ~12 mahine.
- **10th class ke student ki tarah samjhao.** Simple **Hinglish** (Roman script), lekin headings, technical terms, code aur file names English me.
- Engaging aur "addictive", boring bilkul nahi:
  - 🎬 Kahani se shuru karo, Indian everyday analogies ke saath (cricket, chai tapri, Swiggy/Zomato, school, WhatsApp, IRCTC, UPI, Bollywood).
  - Chhote paragraphs, tables, emojis moderate.
  - "Socho…" wale sawal, fun facts, 🐛 Bug dhundho, 🌶️ spicy optional tasks.
  - End me cliffhanger teaser.
- Har naya term: pehle simple words + analogy, phir depth. Language simple ho, lekin content job-level ka real aur deep ho.
- Har din hands-on ho. Har Day ka structure: 📖 Samjho (poore notes, outline nahi) → 💻 Code karo (expected Output ke saath) → 🧪 Khud karo (3-4 checkbox missions, aakhri 🌶️) → 💡 tip → `✅ Day N done? → python tracker/progress.py log <ID> N "..."` 🔥
- `## 📅 Day N` sections ki ginti = badges.csv me us chapter ke `days`.
- Filler nahi. Har section complete aur useful.

### Har chapter ke sections (isi order me)
Header block (Time/Badge/XP, "Is chapter ke baad tum kar paoge", "Pehle ye aana chahiye" links ke saath) → 🎬 Kahani → 📅 Day 1..N → **📝 Complete Revision Notes** → 🧠 Quiz Time → 👾 Boss Fight → 💼 Interview Corner → 🌍 Real Duniya me → 📚 Free Resources → ✅ Chapter Checklist → 🏅 Achievement Unlocked → ⏭️ Agle Chapter me.

Har section me kya hona chahiye:
- **📝 Complete Revision Notes:** standalone notes, taaki learner bina Days dobara padhe poora chapter revise kar sake. Isme ho: har key concept ki 1-3 line definition, syntax/commands/formulas, ek cheat-sheet table, "⚠️ Common galtiyan" list, aur "🔑 Yaad rakhne wali 5 baatein". Lagbhag 60-120 lines.
- **🧠 Quiz:** 5-8 sawal (concept, "output kya aayega", "bug dhundho" ka mix). Har answer `<details><summary>Answer dekho 👀</summary> ... </details>` me.
- **👾 Boss Fight:** Mission, Steps, acceptance-criteria checkboxes, 🌶️ Bonus. Project `projects/<name>/` me save ho.
- **🌟 Signature Projects:** `projects/SIGNATURE_PROJECTS.md` me 9 bade real-world projects hain (JARVIS, Chat With Your Documents, AI Data Analyst, AI Job Application Assistant, AI Customer Support Agent, AI Interview Coach, Padhai Buddy, Paisa Buddy, AI Code Reviewer Bot), har ek ka version ladder chapters se juda hai. Agar chapter kisi project ka version unlock karta hai (neeche list me "🌟" hint), to Boss Fight ko us version ke saath align karo, aur Boss Fight ke commit line ke baad (Interview Corner se pehle) ek line do: `> 🌟 **Signature Project unlock:** ... [Signature Projects](../projects/SIGNATURE_PROJECTS.md)`.
- **🏅 Achievement:** ASCII box, `python tracker/progress.py done <ID>`, aur git commit/push command.
- **Math intuition** jahan relevant ho: intuition + chhota numeric example + code, heavy derivation nahi.
- **💼 Interview Corner:**
  - DSA chapters: table (LeetCode problem name + number + pattern + approach + complexity), plus 2-3 poore Python solutions.
  - Concept chapters: 5-8 conceptual Q&A.
  - Level 3 aur 4: kam se kam ek **system design** sawal, short walkthrough ke saath.
- **⚖️ Responsible AI corner:** Level 3 aur 4 ke chapters me jahan relevant ho (bias, explainability, privacy, GDPR, EU AI Act, India DPDP Act 2023).
- **Tools table:** jahan naye tools aayein.
- **Boss Checkpoint chapters** (har level ka aakhri chapter) me ye sab ho:
  - level recap / cheat-sheet
  - level ke saare tools ki table
  - mock interview (DSA + conceptual, aur L3/L4 me system design bhi)
  - industry use cases with short architecture
  - level ka time estimate table
  - "Next level me jane se pehle ye check karein" checklist
  - badi celebration

Length: aam taur pe 400-900 lines per chapter. Quality > padding.

### Accuracy rules (bahut zaroori)
- **Fake links ya fake resources bilkul nahi.**
  - Sirf real, well-known resources do: official docs, CS50, freeCodeCamp, 3Blue1Brown, StatQuest, Karpathy "Neural Networks: Zero to Hero", Jay Alammar "The Illustrated Transformer", Hugging Face Courses, fast.ai, DeepLearning.AI short courses, Google ML Crash Course, NeetCode, LeetCode, Pro Git, MIT Missing Semester, SQLBolt, MDN, FastAPI/PyTorch/Docker/Kubernetes docs, OWASP Top 10 for LLM Applications, NIST AI RMF, EU AI Act official text, aur famous papers.
  - URL sirf tab do jab 100% sure ho. Warna naam likho aur "search karein" bolo.
  - Jahan doubt ho, "verify karein" likho.
- **Knowledge cutoff:** AI libraries ki APIs tez badalti hain (LangChain, LlamaIndex, LangGraph, CrewAI, AutoGen/Microsoft Agent Framework, RAGAS, Pinecone, OpenAI SDK, Gemini SDK, vLLM, TGI…).
  - Framework code minimal rakho aur "⚠️ API badal sakti hai, official docs verify karein" note do.
  - Concept dikhane ke liye pehle plain Python/NumPy implementation do, phir framework version.
- **Code:** Python 3.11+. Stdlib/NumPy snippets chala ke output verify karo. API key ya GPU wala code dhyan se review karo.
- **Claude (Anthropic) SDK** primary LLM provider hai. Rules:
  - **Setup:**
    - `pip install anthropic`, phir `client = anthropic.Anthropic()`.
    - Credentials: pehle `ant auth login` (browser sign-in) batao, uske baad option ke roop me `ANTHROPIC_API_KEY`.
  - **Model:** `MODEL = os.getenv("LLM_MODEL", "claude-opus-5-5")`.
    - Practice ke liye sasta model (jaise `claude-haiku-5-5`) learner ki choice hai; pricing page check karne ko bolo.
    - Model IDs khud invent mat karo. Current list official docs se verify karo.
  - **Basic call:**
    - `client.messages.create(model=MODEL, max_tokens=16000, system="...", messages=[...])`.
    - Text padhne ke liye `for b in resp.content: if b.type == "text"`.
    - Content padhne se pehle `resp.stop_reason` check karo (`end_turn`, `max_tokens`, `tool_use`, `refusal`).
  - **Streaming:** `with client.messages.stream(...) as stream: for text in stream.text_stream: ...`, phir `stream.get_final_message()`.
  - **Multi-turn:** history me `{"role": "assistant", "content": resp.content}` (poori content list) append karo.
  - **Sampling params:** current Claude models `temperature` / `top_p` / `top_k` reject karte hain (400 error).
    - Inhe concept ke roop me NumPy softmax-with-temperature demo ya Hugging Face `generate()` se sikhao.
    - Claude pe reasoning depth `output_config={"effort": "low"|"medium"|"high"|"xhigh"|"max"}` se control hoti hai.
  - **Prefill aur JSON:** assistant "prefill" allowed nahi hai. JSON ke liye structured outputs ya tool schema use karo.
  - **Tool use:**
    - Tool definition: `tools=[{"name", "description", "input_schema"}]`.
    - Loop jab tak `stop_reason == "tool_use"`. Saare `tool_result` blocks ek hi user message me bhejo; failure pe `"is_error": True`.
    - `tool_choice` `any`/`tool` claude-opus-5-5 pe 400 deta hai. `auto` use karo aur prompt se guide karo.
    - `"strict": True` lagane se schema-valid input milta hai.
  - **Embeddings:** Anthropic ka embeddings endpoint nahi hai. `sentence-transformers` (`all-MiniLM-L6-v2`) use karo.
  - **PDF input:**
    - Content block: `{"type": "document", "source": {"type": "base64", "media_type": "application/pdf", "data": b64}, "citations": {"enabled": True}}`.
    - Ye block text block se pehle aata hai.
  - **Prompt caching:** `cache_control={"type": "ephemeral"}` top-level arg ke roop me do. Kaam kiya ya nahi, `usage.cache_read_input_tokens` se verify karo.
  - **Message Batches:** async processing, lagbhag 50% sasta.
  - **Cloud par Claude** (sab "verify karein"):
    - Bedrock: `AnthropicBedrockMantle(aws_region=...)`, model `"anthropic.claude-opus-5-5"`.
    - Vertex: `AnthropicVertex(project_id=..., region="global")`.
    - Microsoft Foundry: `AnthropicFoundry`.
  - Inke alawa koi bhi Claude feature (structured outputs, OpenTelemetry, refusal fallbacks) likhne se pehle official docs dekho. SDK signatures guess mat karo.
- **OpenAI / Gemini examples:**
  - Chhote rakho.
  - Model name env var se lo.
  - "⚠️ SDK syntax verify karein" note do.

### Process
- Ek-ek chapter likho, order me.
- Har chapter ke baad check karo:
  - Day count sahi hai
  - Header values sahi hain
  - Links sahi filenames pe point karte hain
  - `<details>` aur code fences balanced hain
  - Revision Notes Quiz se pehle hain
- Checker script chalao: `python _template/validate_chapters.py .`. "broken link" sirf un chapters ke liye OK hai jo abhi bane nahi.
- 3-5 chapters ke baad commit + push karo.
- Is file (`CONTINUE_PROMPT.md`) ki "Bache hue chapters" list me bane hue chapter `[x]` karo.

## PROMPT END 👆

---

## 📊 Status (16 Dec 2026)

**Bane hue (51/73):** L0-CH00, L1-CH01, L1-CH02, L1-CH03, L1-CH04, L1-CH05, L1-CH06, L1-CH07, L1-CH08, L1-CH09, L1-CH10, L1-CH11, L1-CH12, L1-CH13, L1-CH14, L1-CH15, L1-CH16, L1-CH17, L1-CH18, L2-CH01, L2-CH02, L2-CH03, L2-CH04, L2-CH05, L2-CH06, L2-CH07, L2-CH08, L2-CH09, L2-CH10, L2-CH11, L2-CH12, L2-CH13, L2-CH14, L2-CH15, L2-CH16, L2-CH17, L3-CH01, L3-CH02, L3-CH03, L3-CH04, L3-CH05, L3-CH06, L3-CH07, L3-CH09, L3-CH10, L4-CH01, L4-CH09, C-CH01, C-CH02, C-CH03, C-CH04

## 📋 Bache hue chapters (22 bache), har ek me kya cover karna hai

### Level 1: Foundation (`01-level-1-foundation/`)
- [x] `ch05-strings-files-json-errors.md` (L1-CH05):
  - string methods deep + slicing + split/join, pathlib, open/with
  - text/CSV/JSON read-write
  - try/except/else/finally, raise, custom exceptions, datetime
  - **Boss:** CLI Expense Tracker (functions version), JSON me save, argparse ke saath
- [x] `ch06-oop-classes-objects.md` (L1-CH06):
  - class/object (blueprint analogy), `__init__`/self, inheritance + super()
  - polymorphism, encapsulation, @property
  - dunder methods (`__str__`, `__repr__`, `__eq__`, `__len__`), @dataclass, composition vs inheritance
  - frameworks (FastAPI, PyTorch, LangChain) class-based kyun hain
  - **Boss:** Expense Tracker ko `Expense` dataclass + `ExpenseTracker` class me refactor karo
- [x] `ch07-pro-python-setup.md` (L1-CH07):
  - venv, pip, requirements.txt, uv (verify)
  - .env + python-dotenv + .gitignore
  - project structure (src/, tests/), type hints, ruff, pytest, logging, VS Code debugger
  - **Boss:** tracker ko tests aur README ke saath package karo
- [x] `ch08-git-aur-github.md` (L1-CH08):
  - init/add/commit/status/log/diff, .gitignore
  - branching, merge, merge conflict (jaan boojh ke banao aur fix karo)
  - clone/push/pull/fetch, PR workflow, forks, achhe commit messages
  - secret commit ho jaaye to pehle rotate karo
  - **Boss:** feature branch + PR + conflict resolve
- [x] `ch09-linux-command-line.md` (L1-CH09):
  - Linux kyun (servers), WSL2, navigation, file ops, permissions/chmod
  - pipes & redirects, grep/find/wc/sort/uniq
  - processes (ps/top/kill), env vars & PATH, ssh + ssh-keygen, bash scripts, cron
  - **Boss:** `projects/` ka backup script + mini log analysis
- [x] `ch13-math-probability-statistics.md` (L1-CH13):
  - probability, conditional probability (LLM = P(next token | context)), distributions
  - Bayes (spam filter), expected value
  - mean/median/mode, variance/std, normal distribution
  - percentiles p50/p95/p99 (latency), correlation vs causation, sampling, `random` se simulations
  - **Boss:** dice/coin simulator + exam-score stats analyzer
- [x] `ch14-dsa-bigo-arrays-hashmaps.md` (L1-CH14):
  - Big-O (timing experiments ke saath), arrays, strings, hashmaps/sets, prefix sum
  - LeetCode: #1, #217, #242, #49, #347, #169, #268, #1480, #238
  - **Boss:** 10 problems `projects/dsa/` me, tests ke saath
- [x] `ch15-dsa-two-pointers-sliding-window-binary-search.md` (L1-CH15):
  - two pointers (#125, #283, #88, #167)
  - sliding window (#121, #643, #3)
  - sorting (bubble/insertion/merge intuition, `sorted(key=)`, stability)
  - binary search (#704, #35, #278)
- [x] `ch16-machine-learning-intro.md` (L1-CH16):
  - rules vs ML, supervised/unsupervised/self-supervised (LLM pretraining), RL (RLHF preview)
  - features/labels, train/val/test, data leakage
  - overfitting/underfitting, bias-variance
  - accuracy/precision/recall/F1, confusion matrix, imbalanced data
  - scikit-learn demo (DecisionTree depth None vs 3)
  - **Boss:** pehla ML model notebook
- [x] `ch17-pehla-ai-chatbot.md` (L1-CH17):
  - LLM kya hai, tokens, messages format, system prompt
  - stateless API & history, streaming, usage/cost
  - error handling, stop_reason (refusal, max_tokens), secrets hygiene
  - Days me step-by-step CLI chatbot: single call → memory loop → persona → streaming → /reset /save /exit + usage
  - Day 5: FastAPI `/chat` wrapper ya Streamlit/Gradio UI, provider-agnostic base class
  - Responsible AI preview
- [x] `ch18-level-1-boss-checkpoint.md` (L1-CH18):
  - Level 1 recap, tools table
  - mock interview (Python, Git, Linux, SQL, HTTP, DSA easy, ML, LLM API)
  - industry use cases (HR FAQ bot, ticket triage, SQL reporting, log analysis)
  - week-by-week time table, next-level checklist, celebration
  - Teaser link: `../02-level-2-ml-early-genai/ch01-numpy.md`

### Level 2: ML + Early GenAI (`02-level-2-ml-early-genai/`)
- [x] `ch03-scikit-learn-workflow.md` (L2-CH03):
  - fit/predict, StandardScaler, OneHotEncoder, ColumnTransformer, Pipeline
  - cross-validation
  - models: linear/logistic, kNN, tree, random forest, k-means
  - metrics + ROC-AUC, GridSearchCV, joblib
  - **Boss:** end-to-end classifier pipeline
- [x] `ch04-math-loss-gradient-descent-backprop.md` (L2-CH04):
  - MSE/MAE/cross-entropy ("surprise" intuition), derivative = slope
  - gradient descent (learning rate, overshoot, local minima, batch/mini-batch/SGD)
  - chain rule, backprop on a tiny computational graph
  - **Boss:** linear + logistic regression from scratch, loss curve ke saath
- [x] `ch05-neural-networks.md` (L2-CH05):
  - neuron, activations (sigmoid/ReLU/softmax), layers, forward pass, backprop, epochs/batches
  - dropout/regularization/early stopping, vanishing gradients
  - NumPy NN jo XOR seekhe
  - **Boss:** make_moons + decision boundary plot
- [x] `ch06-pytorch-basics.md` (L2-CH06):
  - tensors, device (Colab GPU), autograd, nn.Module
  - loss/optimizer, training loop, Dataset/DataLoader, eval mode, state_dict
  - **Boss:** FashionMNIST classifier, >85% accuracy
- [x] `ch07-dsa-linked-list-stack-queue.md` (L2-CH07):
  - linked list (train coaches), stack (plates), queue (ticket line), deque, monotonic stack
  - LeetCode: #206, #21, #141, #876, #20, #155, #232, #739, #2, #19
- [x] `ch08-dsa-trees-recursion.md` (L2-CH08):
  - recursion (base case, call stack), binary tree, DFS pre/in/post, BFS, BST
  - LeetCode: #104, #226, #100, #101, #102, #98, #235, #230, #543
- [x] `ch11-llm-andar-se-kaise-kaam-karta-hai.md` (L2-CH11):
  - pretraining, scaling, instruction tuning, RLHF/RLAIF
  - context window, knowledge cutoff
  - greedy/temperature/top-k/top-p (NumPy demo; note: Claude ye params reject karta hai, `effort` use hota hai)
  - hallucination, reasoning models, closed vs open, cost per token
- [x] `ch12-prompt-engineering.md` (L2-CH12):
  - prompt anatomy (role, task, context, format, constraints, examples)
  - zero-shot, few-shot, chain-of-thought, XML tags, JSON output, system prompts
  - f-string templates, test set se prompt iteration, prompt injection preview
  - Claude labs
- [x] `ch13-llm-apis-claude-openai-gemini.md` (L2-CH13):
  - Claude deep-dive: messages, streaming, usage, errors, stop_reason, effort, structured outputs
  - OpenAI/Gemini short examples
  - provider-agnostic wrapper, retries, cost calculator, prompt caching, batches
  - **Boss:** multi-provider CLI
- [x] `ch14-embeddings-semantic-search.md` (L2-CH14):
  - 🌟 Boss = AI Customer Support Agent v0.5 (FAQ brain) + Chat With Your Documents v0.5
  - sentence-transformers, normalize, cosine, NumPy top-k
  - keyword vs semantic search, simple evaluation
  - **Boss:** FAQ semantic search (~30 FAQs)
- [x] `ch15-backend-auth-jwt-rate-limiting.md` (L2-CH15):
  - authn vs authz, sessions vs tokens, password hashing (`hashlib.pbkdf2_hmac`)
  - JWT anatomy, OAuth 2.0 (auth code + PKCE, client credentials), API keys
  - API versioning, rate limiting (fixed/sliding window, token bucket, pure Python me implement karo)
  - CORS, FastAPI protected endpoint
- [x] `ch16-boss-pdf-qa-bot-simple-rag.md` (L2-CH16), 5 din:
  - 🌟 Boss = Chat With Your Documents v1; bonus: Job Assistant v2 (resume vs saved JDs)
  - pypdf load, chunk with overlap, sentence-transformers embed, NumPy/FAISS store
  - top-k retrieve, grounded prompt ("I don't know" handling)
  - Claude answer with page sources, CLI → Streamlit/Gradio
  - Claude native PDF + citations se comparison, 10-question eval, README
- [x] `ch17-level-2-boss-checkpoint.md` (L2-CH17):
  - recap, tools table, mock interview
  - use cases (support bot, code assistant, document Q&A)
  - time table, next-level checklist, celebration
  - Teaser link: `../03-level-3-genai-engineering/ch01-rag-loading-chunking.md`

### Level 3: GenAI Engineering (`03-level-3-genai-engineering/`)
- [x] `ch02-rag-vector-databases.md` (L3-CH02):
  - ANN (HNSW, IVF), distance metrics
  - FAISS, Chroma, Pinecone, pgvector (SQL), Qdrant/Weaviate/Milvus
  - comparison table, metadata filtering, upserts/re-indexing
  - NumPy baseline → FAISS → Chroma
- [x] `ch03-rag-retrieval-reranking-citations.md` (L3-CH03):
  - top-k, thresholds, MMR (implement), query rewriting, multi-query, HyDE
  - cross-encoder reranking, parent-document, context + token budget
  - citations, "I don't know"
  - recall@k / MRR / nDCG Python me
- [x] `ch04-langchain-vs-llamaindex.md` (L3-CH04):
  - framework kab use karein, kab plain Python
  - LangChain (LCEL, retrievers), LlamaIndex (index, query engine)
  - ek hi mini-RAG teeno tareeke se, pros/cons, lock-in
- [x] `ch05-function-calling-tool-use.md` (L3-CH05):
  - 🌟 Boss = JARVIS v1 ya AI Customer Support Agent v1 (search_faq, get_order_status, create_ticket); Data Analyst v2 / Paisa Buddy v2 unlock
  - concept (manager delegates), JSON schema
  - full manual Claude tool-use loop, parallel tool calls, is_error, strict
  - security (validate, allowlist, never eval), tool design
  - MCP (Model Context Protocol) intro
- [x] `ch06-ai-agents-react-planning-memory.md` (L3-CH06):
  - 🌟 JARVIS v2 (planning + long-term memory)
  - workflow vs agent, ReAct, plan-and-execute, reflection
  - memory types, stopping conditions, cost limits, human-in-the-loop
  - scratch se ReAct research agent with Claude tools
- [x] `ch07-multi-agent-langgraph-crewai-autogen.md` (L3-CH07):
  - 🌟 AI Customer Support Agent v2 (router → FAQ / order / escalation agents)
  - multi-agent kab madad karta hai, kab nuksan
  - patterns: supervisor, router, hierarchical, debate
  - LangGraph (state/nodes/edges/checkpointing), CrewAI, AutoGen → Microsoft Agent Framework (verify)
  - plain Python supervisor-worker → LangGraph version
- [ ] `ch08-open-source-models-quantization.md` (L3-CH08):
  - 🌟 Paisa Buddy v3 (local model, data device se bahar nahi)
  - Llama, Mistral, Qwen, Gemma, DeepSeek, Phi; licenses
  - HF transformers pipeline, Ollama, llama.cpp + GGUF
  - quantization (FP16/INT8/4-bit, NF4, GPTQ, AWQ) memory math ke saath
  - self-host vs API tradeoff table
- [ ] `ch11-evaluation-ragas-llm-judge.md` (L3-CH11):
  - 🌟 eval sets: Chat With Docs v2, Data Analyst v3 (execution accuracy), Interview Coach v3 (judge calibration), Code Reviewer v3
  - golden datasets, faithfulness / answer relevancy / context precision / context recall
  - RAGAS (verify)
  - LLM-as-judge (rubrics, pairwise, biases), hallucination detection
  - human eval, prompt regression tests
  - simple Claude judge + eval harness
- [ ] `ch12-guardrails-aur-safety.md` (L3-CH12):
  - input/output guardrails, prompt injection/jailbreak intro
  - PII (regex + Presidio), topic restriction, Pydantic validation
  - NeMo Guardrails / Guardrails AI (verify), `refusal` handling
  - guardrail pipeline in Python
- [ ] `ch13-responsible-ai-compliance.md` (L3-CH13):
  - bias, fairness, explainability (SHAP/LIME; LLM citations)
  - GDPR principles, India DPDP Act 2023
  - EU AI Act (risk tiers, GPAI, timeline: verify)
  - NIST AI RMF, model cards, project checklist
- [ ] `ch14-dsa-graphs.md` (L3-CH14):
  - representations, BFS/DFS, grid, topological sort, union-find, Dijkstra
  - LeetCode: #200, #133, #207, #210, #994, #417, #684, #743, #127
- [ ] `ch15-dsa-dynamic-programming.md` (L3-CH15):
  - recursion → memo → tabulation
  - LeetCode: #70, #198, #322, #300, #62, #1143, #72, #416, #139
- [ ] `ch16-boss-enterprise-document-assistant.md` (L3-CH16), 7 din:
  - 🌟 = Chat With Your Documents v3
  - multi-doc ingestion + metadata, per-group access control
  - vector DB, reranking, citations, FastAPI streaming
  - SQLite logging (query/answer/latency/tokens/cost)
  - golden dataset + judge eval, PII guardrail
  - README + architecture diagram + demo GIF
- [ ] `ch17-level-3-boss-checkpoint.md` (L3-CH17):
  - recap, tools table, mock interview
  - 2 system design walkthroughs: 10k employees ka RAG assistant; support agent with tools
  - use cases, time table, next-level checklist, celebration
  - Teaser link: `../04-level-4-production-llmops/ch01-async-fastapi-streaming-queues.md`

### Level 4: Production + LLMOps (`04-level-4-production-llmops/`)
- [ ] `ch02-docker.md` (L4-CH02):
  - container vs VM, layers/caching
  - Dockerfile for FastAPI LLM app (slim, non-root, multi-stage), .dockerignore
  - secrets, docker compose (app + redis + postgres/pgvector), volumes, healthchecks
- [ ] `ch03-kubernetes.md` (L4-CH03):
  - pods, deployments, services, ingress, ConfigMaps/Secrets
  - requests/limits, probes, HPA, rolling updates, GPU node pools
  - kubectl, kind/minikube, Helm
  - FastAPI app ke liye full YAML
- [ ] `ch04-cicd-for-llm-apps.md` (L4-CH04):
  - 🌟 AI Code Reviewer Bot v2 (GitHub Action on PRs)
  - GitHub Actions (ruff, pytest, image build/push, deploy)
  - CI me eval-gate, CI secrets, dev/staging/prod
  - blue-green/canary/rollback, prompt/model/dataset versioning
  - MLOps vs LLMOps
- [ ] `ch05-llmops-serving-caching-cost-latency.md` (L4-CH05):
  - vLLM (PagedAttention, continuous batching), TGI (status verify), Ollama vs vLLM
  - TTFT / tokens per sec / p95, cost formula, token budgeting
  - prompt caching, semantic caching (implement), model routing
  - batches, context trimming, streaming, refusal fallbacks (beta: verify)
- [ ] `ch06-observability-tracing.md` (L4-CH06):
  - logs/metrics/traces, LLM calls me kya log karna hai (PII caution ke saath)
  - OpenTelemetry (spans/attributes/exporters), LangSmith, Langfuse
  - dashboards, alerts, Python tracing decorator
- [ ] `ch07-cloud-ai-services.md` (L4-CH07):
  - AWS Bedrock + SageMaker, Azure OpenAI / AI Foundry, Google Vertex AI, comparison
  - Claude on Bedrock/Vertex/Foundry
  - IAM, private networking, data residency
  - Lambda / Cloud Run / Container Apps, pricing (verify)
- [ ] `ch08-data-pipelines-spark-airflow-dvc.md` (L4-CH08):
  - batch vs streaming, ETL vs ELT, PySpark basics
  - Airflow DAG for nightly RAG re-index, Kafka
  - data quality, DVC, Delta/Iceberg, RAG ingestion pipeline design
- [ ] `ch10-advanced-rag-hybrid-graphrag.md` (L4-CH10):
  - naive RAG ki limits, BM25 + vector hybrid, RRF (implement)
  - GraphRAG (verify), multi-hop + query decomposition, agentic RAG
  - contextual chunk enrichment, long-context vs RAG, eval
- [ ] `ch11-eval-at-scale-ab-testing.md` (L4-CH11):
  - offline eval pipelines, prod logs se eval sets (privacy ke saath)
  - online metrics (thumbs, task success, deflection, cost/latency)
  - A/B testing (sample size, p-value simulation), shadow, canary, interleaving
  - pitfalls (peeking, novelty effect)
- [ ] `ch12-advanced-responsible-ai-eu-ai-act.md` (L4-CH12):
  - bias audit end-to-end, model/system cards, datasheets
  - EU AI Act in production (obligations, timeline: verify)
  - human oversight, incident response
  - DPDP Act + Rules (verify), ISO/IEC 42001, NIST AI RMF
  - LLM feature launch compliance checklist
- [ ] `ch13-genai-system-design-interviews.md` (L4-CH13):
  - answer framework, capacity & cost math
  - 5 walkthroughs: (a) 50k-employee enterprise RAG, (b) support agent + human handoff, (c) code assistant, (d) document intelligence (invoice/contract), (e) LLM gateway (routing, rate limits, caching, cost tracking, fallbacks)
  - follow-up questions
- [ ] `ch14-capstone-multi-agent-platform.md` (L4-CH14), 14 din:
  - 🌟 = AI Customer Support Agent v3 (production platform)
  - "Enterprise Knowledge + Action Assistant": supervisor agent → RAG / SQL / action agents
  - FastAPI async + streaming, auth
  - Docker compose → K8s/cloud, CI/CD with eval gate
  - Langfuse/OTel, guardrails + security tests, eval suite, cost dashboard
  - docs (README, architecture, system card, runbook), demo video
- [ ] `ch15-final-boss-checkpoint.md` (L4-CH15):
  - poore roadmap ka recap, final mock interview, job-readiness checklist
  - aage kya karein, career chapters ke links, mega celebration

### Career (`05-career/`)
- [ ] `ch05-interview-strategy-salary-negotiation.md` (C-CH05):
  - 🌟 AI Interview Coach se mock interviews practice
  - India MNC/GCC interview loops (OA, DSA, ML/GenAI, system design, project deep dive, HR)
  - 8-week prep plan, STAR examples
  - CTC structure (fixed, variable, joining bonus, RSU/ESOP), negotiation scripts, offer comparison
  - Salary numbers invent mat karo: levels.fyi / AmbitionBox / Glassdoor point karo ("verify karein")
  - End me `../README.md` link + celebration
