# 👥 L3-CH07: Multi-Agent Systems: LangGraph CrewAI AutoGen

> ⏱️ **Time:** 5 din (2 ghante/din) · 🏅 **Badge:** 👥 Squad Leader · ⭐ **XP:** 5 × 20 + 100 = 200
> 🎯 **Is chapter ke baad tum kar paoge:** Data aur trade-offs ke saath tay karna ki multi-agent kab madad karta hai aur kab nuksan, router/supervisor/hierarchical/debate patterns plain Python me banana, LangGraph me state, nodes, edges, checkpointing aur human-in-the-loop (interrupt/resume) lagana, CrewAI aur AutoGen → Microsoft Agent Framework ko pehchaanna, aur multi-agent system ka routing eval karna.
> 📌 **Pehle ye aana chahiye:** [L3-CH06: AI Agents: ReAct Planning Memory](ch06-ai-agents-react-planning-memory.md), [L3-CH05: Function Calling aur Tool Use](ch05-function-calling-tool-use.md), [L3-CH04: LangChain vs LlamaIndex](ch04-langchain-vs-llamaindex.md)

---

## 🎬 Kahani: Gully cricket vs IPL ka dugout 🏏

**Gully cricket** me ek hi ladka sab karta hai: batting, bowling, umpiring, aur ball naale me gayi to wahi nikaalta hai. 😅 Chhota match hai, chal jaata hai.

**IPL** me alag kahani: **captain** faisle leta hai, **bowling coach** sirf bowlers dekhta hai, **analyst** laptop pe data, **physio** chot sambhalta hai. Har ek ka **kaam alag, jaankari alag, permission alag** (physio team select nahi karta!). Isliye bada tournament jeet paate hain.

Lekin socho ek team me **5 captain** ho jaayein. Har over pe meeting, sab apni chalayein, koi kisi ki baat poori na sune. Match haarna pakka. 🤦

AI agents me bhi yahi hai:
- Chhota kaam? **Ek agent** (gully cricket) kaafi hai, aur sasta bhi.
- Bada, alag-alag skills wala kaam? **Multi-agent team** (IPL dugout) madad kar sakti hai.
- Lekin galat design = "5 captain" wali team: **zyada paisa, zyada confusion, kharab result.**

Is chapter me hum team banana seekhenge, pehle plain Python me (taaki andar ka kaam dikhe), phir **LangGraph** me, aur **CrewAI** aur **AutoGen → Microsoft Agent Framework** se milenge. Aur sabse zaroori: data se tay karna ki team chahiye bhi ya nahi. 🏆

---

## 📅 Day 1: Team kab, akela kab? + Patterns 🧭

### 📖 Samjho

**Multi-agent system** = kai agents (har ek: apna prompt + apne tools + apna model + apni memory), jo milke ek kaam karte hain. Har agent ka **context alag** hota hai.

**Single agent kab thakta hai?** 😓
- **Bahut saare tools** (30+): galat tool chunne lagta hai.
- **Bahut lamba context:** research ke 50 pages ek hi context me.
- **Alag permissions chahiye:** FAQ wale ko order data ki zaroorat hi nahi.
- **Alag skills/models:** routing sasta model kar le, complex refund case bada model.

**Multi-agent ke fayde** ✅

| Fayda | Matlab |
|---|---|
| **Context isolation** | Har agent ka context chhota aur focused; research ke kachre se main agent bacha |
| **Specialization** | Chhote, saaf prompts + kam tools = behtar tool chunav |
| **Parallelism** | 5 sub-sawal 5 agents ek saath (fan-out) |
| **Least privilege** | Har agent ko sirf apne tools; ek ki galti poore system ki galti nahi |
| **Model per agent** | Sasta model simple kaam pe, bada model mushkil pe |

**Multi-agent ke nuksaan** ❌

| Nuksaan | Matlab |
|---|---|
| **Tokens ka dher** | Har agent apna prompt + context padhta hai. Anthropic ne apne multi-agent research system ke baare me likha ki agents normal chat se ~4× aur multi-agent systems ~15× tokens tak le sakte hain (verify karein: "How we built our multi-agent research system", 2025) |
| **Handoff me jaankari kho jaana** | "Telephone game": A ne B ko adhoori baat batayi |
| **Coordination failures** | Do agents same kaam dobara, ya ek doosre ke ulat kaam, ya ping-pong |
| **Latency** | Zyada hops = zyada wait (jab tak parallel na ho) |
| **Debugging aur eval mushkil** | Galti kis agent ki thi? |

Research bhi yahi kehta hai: "Why Do Multi-Agent LLM Systems Fail?" (2025) paper ne failures ko 3 badi categories me baanta: **specification problems** (role/task saaf nahi), **inter-agent misalignment** (baatcheet me gadbad), aur **task verification** (kisi ne check hi nahi kiya). (Search karein.)

**Faisla kaise karein?** 🧭 Pehle **single agent + achhe tools** banao aur eval karo. Multi-agent tab jab:
1. Kaam **naturally parallel** ho (alag-alag sources pe research), ya
2. Context ek agent me **fit na ho**, ya
3. **Alag permissions/teams** chahiye (orders vs refunds vs HR data), ya
4. Single agent eval me fail ho raha ho aur wajah "bahut tools/instructions" ho.

**Patterns** 🧩

| Pattern | Kaise | Kab | Analogy |
|---|---|---|---|
| **Router** | Ek baar classify, phir ek specialist | Alag-alag type ke sawal | Hospital reception → department |
| **Supervisor** | Central agent baar-baar tay kare agla worker kaun, results jode | Multi-step, multi-skill kaam | Captain + players |
| **Hierarchical** | Supervisors ke upar supervisor | Bahut badi team | Company: CEO → managers → team |
| **Sequential pipeline** | A → B → C fixed order | Har step alag skill | Factory assembly line |
| **Parallel fan-out/fan-in** | Kai workers ek saath, phir jodo | Independent sub-tasks | Group project: sab ek chapter |
| **Debate + judge** | 2+ agents alag pakhsh rakhein, judge tay kare | High-stakes faisle, fact-checking | Court: vakeel + judge |
| **Handoff / swarm** | Agent seedha doosre ko control de de | Conversational flows | Call center transfer |

### 💻 Code karo

Sabse simple multi-agent: **router + 3 specialists**, har ek ki apni permissions. `projects/l3ch07/squad_router.py`:

```python
"""Router pattern: ek router, teen specialist agents. Har agent ka apna prompt, apne tools, apna model."""
import re
from dataclasses import dataclass


@dataclass
class Agent:
    name: str
    system: str
    tools: frozenset
    model: str = "claude-opus-5-5"

    def can_use(self, tool):
        return tool in self.tools


AGENTS = {
    "faq": Agent("faq", "Sirf ChaiKart policy ke sawal. Order data tumhare paas nahi hai.",
                 frozenset({"search_faq"}), model="claude-haiku-5-5"),        # sasta model kaafi
    "order": Agent("order", "Order status aur ETA. Hamesha get_order_status se, andaaza nahi.",
                   frozenset({"get_order_status"})),
    "escalation": Agent("escalation", "Complaints aur refund. Refund > Rs 500 pe insaan ki approval.",
                        frozenset({"get_order_status", "create_ticket", "request_refund"})),
}
ALL_TOOLS = ["search_faq", "get_order_status", "create_ticket", "request_refund"]


def route(message):
    """Asli me: Claude (sasta model) + structured output {agent, confidence}."""
    m = message.lower()
    if re.search(r"refund|thanda|kharab|galat item|complaint", m):
        return "escalation"
    if re.search(r"ck\d{4}|kahan|kab aayega|status", m):
        return "order"
    return "faq"


if __name__ == "__main__":
    print(f"{'agent':<11}{'model':<17}" + "".join(f"{t:<18}" for t in ALL_TOOLS))
    for a in AGENTS.values():
        print(f"{a.name:<11}{a.model:<17}" + "".join(f"{'✅' if a.can_use(t) else '—':<18}" for t in ALL_TOOLS))
    print()
    for msg in ["Gold membership ke fayde?", "CK1042 kahan hai?", "CK1042 me samosa thanda tha, refund do",
                "Delivery fee kitni hai?"]:
        print(f"💬 {msg:<42} -> 🧭 {route(msg)}")
```

**Output:**
```
agent      model            search_faq        get_order_status  create_ticket     request_refund    
faq        claude-haiku-5-5 ✅                 —                 —                 —                 
order      claude-opus-5-5  —                 ✅                 —                 —                 
escalation claude-opus-5-5  —                 ✅                 ✅                 ✅                 

💬 Gold membership ke fayde?                  -> 🧭 faq
💬 CK1042 kahan hai?                          -> 🧭 order
💬 CK1042 me samosa thanda tha, refund do     -> 🧭 escalation
💬 Delivery fee kitni hai?                    -> 🧭 faq
```

**Kya dekha?** 🔍
- **Permission matrix:** FAQ agent ke paas `request_refund` hai hi nahi. Koi prompt injection FAQ agent ko refund karwa hi nahi sakta. Ye L3-CH05 ka "least privilege" hai, ab **agent level** pe. 🔐
- **Model per agent:** FAQ jaise simple kaam pe sasta model (`claude-haiku-5-5`) try kar sakte ho. Kaunsa model "kaafi" hai, ye **eval** se tay karo (Day 5), andaaze se nahi.
- Router ek **workflow** hai (L3-CH06 Day 1)! Multi-agent ka matlab hamesha "agents ki baatcheet" nahi; aksar ek saaf router + focused specialists hi best design hota hai.

### 🧪 Khud karo (Mission)

- [ ] `AGENTS` me ek `payments` agent jodo (tools: `get_payment_status`, `retry_upi_refund`). Permission matrix me dikha?
- [ ] 5 aise messages socho jo **do** agents ke kaam ke hain ("CK1042 kahan hai aur refund policy kya hai?"). Router inke saath kya karta hai? Isse kya problem hogi? (Day 2 ka supervisor iska ilaaj hai.)
- [ ] Apne 2 project ideas lo aur upar ke 4 sawalon se tay karo: single agent ya multi-agent? Ek line reason.
- [ ] 🌶️ L3-CH05 ke support bot ke **saare** tools ek single agent ko do, aur yahi tools 3 specialists me baanto. 20 sawal pe asli Claude se dono chalao: tool chunav accuracy, total tokens, latency compare karo.

> 💡 **Pro tip:** Interview me "multi-agent kyun?" pe sabse strong jawab: *"Pehle single agent baseline banaya aur eval kiya. Multi-agent tab laaya jab [specific reason: parallel research / permission isolation / context overflow], aur token cost X guna badhne ke bawajood quality Y% badhi."* Data ke saath trade-off = senior engineer wali soch. 📊

✅ **Day 1 done?** → `python tracker/progress.py log L3-CH07 1 "multi-agent pros/cons, patterns, router with per-agent permissions"` 🔥

---

## 📅 Day 2: Supervisor-Worker, plain Python me 👔

### 📖 Samjho

**Router** ek baar faisla karta hai. Lekin message ho: *"CK1042 kahan reh gaya? Samosa bhi thanda tha, refund chahiye. Refund kitne din me aata hai?"*: isme **teen** kaam hain (order, complaint, FAQ). Yahan **supervisor** chahiye: wo baar-baar tay karta hai "ab kaun?", results jodta hai, aur end me jawab deta hai.

```
            ┌────────────── 👔 Supervisor (loop) ──────────────┐
            │  state padho → agla worker chuno → result jodo    │
            └──────┬──────────────┬──────────────┬─────────────┘
                   ▼              ▼              ▼
              📦 order       🎫 escalation     📚 faq
                   └───── shared state ("blackboard") ─────┘
```

**Handoff ka design** (sabse zyada galtiyan yahin hoti hain) 🤝:
- **Kya bhejna hai:** saaf task ("CK1042 ka status aur amount"), zaroori facts, constraints ("refund > ₹500 pe approval"). **Poori history nahi**: worker ka context chhota rakhna hi to maqsad tha!
- **Structured handoff:** `{next, instruction}` jaisa schema (structured output), free text nahi.
- **Shared state vs messages:** workers ke results ek shared **state** ("blackboard") me likho, taaki supervisor ko sab ek jagah dikhe.
- **Supervisor kabhi worker ka result khud na gadhe:** final jawab sirf state me likhe facts se.

**Multi-agent ke khaas failure modes** 🐛:

| Failure | Kya hota hai | Ilaaj |
|---|---|---|
| **Ping-pong** | A → B → A → B ... | Pattern detect karke roko |
| **Max handoffs** | Kabhi khatam nahi | Limit + human handoff |
| **Duplicate kaam** | Do workers same API call | State me "done" list |
| **Conflicting actions** | Ek ne refund kiya, doosre ne cancel | Writes sirf ek agent ke paas, approvals |
| **Lost context** | Worker ko zaroori fact mila hi nahi | Handoff schema me required fields |

### 💻 Code karo

`projects/l3ch07/supervisor.py`:

```python
"""Supervisor-worker (plain Python): supervisor baar-baar tay karta hai kaunsa worker agla, shared state pe."""
from dataclasses import dataclass, field

ORDERS = {"CK1042": {"status": "delivered", "late_min": 35, "amount": 620}}
FAQ = {"refund": "Refund 5-7 working days me original payment method me aata hai."}


@dataclass
class State:
    message: str
    notes: list = field(default_factory=list)         # shared "blackboard": workers yahan likhte hain
    path: list = field(default_factory=list)
    pending_approval: str = ""


# ---- Workers (asli me har ek L3-CH05 wala tool-using Claude agent) ----
def order_worker(state, instruction):
    o = ORDERS["CK1042"]
    return f"CK1042: {o['status']}, {o['late_min']} min late, amount Rs {o['amount']}"


def faq_worker(state, instruction):
    return FAQ["refund"]


def escalation_worker(state, instruction):
    amount = ORDERS["CK1042"]["amount"]
    if amount > 500:                                    # policy: bade refund pe insaan
        state.pending_approval = f"Refund Rs {amount} for CK1042"
        return f"Ticket TKT-0042 bana. Refund Rs {amount} > 500: human approval pending"
    return "Ticket bana, refund auto-approved"


WORKERS = {"order": order_worker, "faq": faq_worker, "escalation": escalation_worker}


def is_ping_pong(path, nxt):
    """A -> B -> A -> B: do workers ke beech atak gaye."""
    return len(path) >= 3 and path[-1] == path[-3] and nxt == path[-2] and nxt != path[-1]


def supervise(state, decide, max_handoffs=5):
    for _ in range(max_handoffs):
        decision = decide(state)                        # asli me: Claude + structured output {next, instruction}
        nxt = decision["next"]
        if nxt == "FINISH":
            return decision["answer"]
        if nxt not in WORKERS:
            state.notes.append(f"[supervisor error] unknown worker {nxt}")
            continue
        if is_ping_pong(state.path, nxt):
            return "⛔ ping-pong (A->B->A->B). Insaan ko handoff."
        state.path.append(nxt)
        worker = WORKERS[nxt]
        result = worker(state, decision["instruction"])
        state.notes.append(f"{nxt}: {result}")
        print(f"  👔 -> {nxt:<10} | {result}")
    return "⛔ max handoffs. Insaan ko handoff."


if __name__ == "__main__":
    msg = "CK1042 kahan reh gaya? Samosa bhi thanda tha, refund chahiye. Refund kitne din me aata hai?"
    plan = iter([
        {"next": "order", "instruction": "CK1042 ka status aur amount"},
        {"next": "escalation", "instruction": "Cold food complaint + refund request"},
        {"next": "faq", "instruction": "Refund timeline"},
        {"next": "FINISH", "answer": "CK1042 35 min late deliver hua. Thande samose ki complaint TKT-0042 bani. "
                                     "Rs 620 refund approval ke baad 5-7 working days me aayega. 🙏"},
    ])
    print("▶ Run 1: normal")
    state = State(msg)
    print("🤖", supervise(state, lambda s: next(plan)))
    print("   path:", state.path, "| approval:", state.pending_approval)

    print("\n▶ Run 2: confused supervisor")
    bad = iter([{"next": n, "instruction": "?"} for n in ["order", "faq", "order", "faq", "order"]])
    print("🤖", supervise(State(msg), lambda s: next(bad)))
```

**Output** (supervisor ke faisle scripted, isliye bina API key):
```
▶ Run 1: normal
  👔 -> order      | CK1042: delivered, 35 min late, amount Rs 620
  👔 -> escalation | Ticket TKT-0042 bana. Refund Rs 620 > 500: human approval pending
  👔 -> faq        | Refund 5-7 working days me original payment method me aata hai.
🤖 CK1042 35 min late deliver hua. Thande samose ki complaint TKT-0042 bani. Rs 620 refund approval ke baad 5-7 working days me aayega. 🙏
   path: ['order', 'escalation', 'faq'] | approval: Refund Rs 620 for CK1042
▶ Run 2: confused supervisor
  👔 -> order      | CK1042: delivered, 35 min late, amount Rs 620
  👔 -> faq        | Refund 5-7 working days me original payment method me aata hai.
  👔 -> order      | CK1042: delivered, 35 min late, amount Rs 620
🤖 ⛔ ping-pong (A->B->A->B). Insaan ko handoff.
```

(Run 1 aur Run 2 ke beech ek khaali line bhi print hoti hai.)

**Kya dekha?** 🔍
- Ek message, **teen workers**, ek jawab. Supervisor ne order ka data (amount ₹620) dekh ke escalation ko bheja, aur escalation ne **policy** ke hisaab se approval maangi. Paise wala faisla agent ne nahi, **insaan** lega. 👩‍⚖️
- Run 2 me supervisor confused tha (order ↔ faq). `is_ping_pong` ne chautha hop **hone se pehle** roka. Bina iske ye `max_handoffs` tak tokens jalata.
- Har worker ka result `state.notes` me hai. Final jawab inhi notes se banna chahiye. Supervisor ko prompt me likho: *"Sirf notes me likhe facts use karo."*

**Asli Claude supervisor** (structured output se faisla):

```python
import os
from typing import Literal
import anthropic
from pydantic import BaseModel
from supervisor import State, supervise

client = anthropic.Anthropic()
MODEL = os.getenv("LLM_MODEL", "claude-opus-5-5")

class Decision(BaseModel):
    next: Literal["order", "escalation", "faq", "FINISH"]
    instruction: str          # worker ke liye saaf task
    answer: str               # sirf FINISH pe; warna ""

SUPERVISOR = ("Tum ChaiKart support supervisor ho. Workers: order (status/amount), escalation (complaint, refund), "
              "faq (policy). Ek baar me ek worker chuno. Jab saare hisse ho jaayein to FINISH aur answer me "
              "sirf notes ke facts se Hinglish jawab likho.")

def claude_decide(state: State) -> dict:
    notes = "\n".join(state.notes) or "(abhi koi notes nahi)"
    resp = client.messages.parse(
        model=MODEL, max_tokens=16000, system=SUPERVISOR, output_format=Decision,
        messages=[{"role": "user", "content": f"Customer: {state.message}\n\nNotes:\n{notes}"}],
    )
    return resp.parsed_output.model_dump()

print(supervise(State("CK1042 kahan hai? Samosa thanda tha, refund chahiye."), claude_decide))
```

Dhyan do: har supervisor faisla = **ek poori LLM call**, aur har worker bhi (asli me) apna tool loop chalata hai. 3 workers + 4 supervisor faisle = 7+ LLM calls ek message pe. **Yahi multi-agent ka "token tax" hai.** 💸

### 🧪 Khud karo (Mission)

- [ ] Ek **duplicate guard** jodo: same worker ko same instruction doosri baar na bheja jaaye (state me `done` set).
- [ ] `escalation_worker` me amount ₹300 karke chalao. Approval chahiye? Final jawab kaise badalna chahiye?
- [ ] Ek **parallel fan-out** version likho: order aur faq workers ek saath (`ThreadPoolExecutor`), phir escalation. Kitne "hops" bache?
- [ ] 🌶️ `claude_decide` ko asli chalao 5 multi-intent messages pe. Kitni baar supervisor ne galat worker chuna ya jaldi FINISH kiya? `Decision` me `reason: str` jodo aur logs padho.

> 💡 **Pro tip:** Supervisor ke prompt me workers ki list **unke kaam aur limits ke saath** likho (jaise tool descriptions likhte the, L3-CH05). Supervisor ke liye worker = ek "tool" hi hai. Achha description = achha routing. 🎯

✅ **Day 2 done?** → `python tracker/progress.py log L3-CH07 2 "supervisor-worker, handoffs, shared state, ping-pong guard"` 🔥

---

## 📅 Day 3: LangGraph: agents ko graph me socho 🕸️

### 📖 Samjho

Ab tak humne loops aur `if` se flow banaya. Jaise-jaise flow bada hota hai (branches, retries, approvals, resume), code ulajhta hai. **LangGraph** (LangChain team ka library) flow ko ek **graph** ki tarah likhwata hai:

| LangGraph cheez | Matlab | Analogy |
|---|---|---|
| **State** (`TypedDict`) | Poore flow ka shared data | Match ka scoreboard |
| **Node** | Ek function: state padho → **partial update** lautao | Ek player ka kaam |
| **Edge** | Node A ke baad node B | Batting order |
| **Conditional edge** | Function tay kare agla node kaunsa | Captain ka faisla |
| `START` / `END` | Shuru aur khatam | Toss aur final whistle |
| **Reducer** (`Annotated[list, operator.add]`) | Update ko **jodna** hai, overwrite nahi | Runs jodte jao |
| **compile()** | Graph ko chalne layak banao | Team sheet submit |
| **Checkpointer** | Har step ke baad state save | Match ka recording |
| **thread_id** | Kiski baatcheet/kaunsa run | Har customer ki alag file |

Kyun LangGraph? ✅ **Cycles** allowed (agent loops), ✅ **checkpointing** (crash ke baad wahin se), ✅ **human-in-the-loop** (Day 4), ✅ graph **visualize** ho sakta hai. ❌ Ek aur dependency + version churn (L3-CH04 ka sabak yaad rakho: **version pin, core logic plain Python me**).

⚠️ LangGraph tez badalta hai. Neeche ka code **langgraph 1.3** pe chala ke check kiya. Purane tutorials me alag import paths ya naam (jaise `MemorySaver`) dikh sakte hain: official docs verify karo.

### 💻 Code karo

```bash
pip install langgraph
```

Day 1 ka router, ab graph me. `projects/l3ch07/graph_router.py`:

```python
"""LangGraph: wahi router, ab graph ke roop me. State + nodes + conditional edges + checkpointing."""
# ⚠️ LangGraph API badal sakti hai: official docs verify karein (langgraph 1.3 pe chala ke check kiya)
import operator
from typing import Annotated, Literal, TypedDict

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph

from squad_router import route


class SupportState(TypedDict):
    message: str
    agent: str
    answer: str
    log: Annotated[list[str], operator.add]          # reducer: har node ka log JUDTA hai, overwrite nahi


def classify(state: SupportState):
    agent = route(state["message"])                   # asli me: sasta Claude model + structured output
    return {"agent": agent, "log": [f"classify -> {agent}"]}


def faq_agent(state: SupportState):
    return {"answer": "Gold Rs 149/mahina: free delivery + 10% cashback.", "log": ["faq_agent"]}


def order_agent(state: SupportState):
    return {"answer": "CK1042 out for delivery, ~15 min.", "log": ["order_agent"]}


def escalation_agent(state: SupportState):
    return {"answer": "Complaint ticket TKT-0042 bana diya.", "log": ["escalation_agent"]}


def pick_agent(state: SupportState) -> Literal["faq", "order", "escalation"]:
    return state["agent"]


builder = StateGraph(SupportState)
builder.add_node("classify", classify)
builder.add_node("faq", faq_agent)
builder.add_node("order", order_agent)
builder.add_node("escalation", escalation_agent)
builder.add_edge(START, "classify")
builder.add_conditional_edges("classify", pick_agent)   # return value = agla node ka naam
for name in ("faq", "order", "escalation"):
    builder.add_edge(name, END)
graph = builder.compile(checkpointer=InMemorySaver())   # har thread ki state yaad

if __name__ == "__main__":
    cfg = {"configurable": {"thread_id": "customer-C01"}}
    out = graph.invoke({"message": "CK1042 kahan hai?"}, cfg)
    print("1️⃣", out["answer"], "|", out["log"])
    out = graph.invoke({"message": "Gold membership ke fayde?"}, cfg)          # same thread, doosra sawal
    print("2️⃣", out["answer"], "|", out["log"])
    other = graph.invoke({"message": "Samosa thanda tha"}, {"configurable": {"thread_id": "customer-C02"}})
    print("👤 C02:", other["log"])
    snap = graph.get_state(cfg)
    print("💾 C01 saved state keys:", sorted(snap.values), "| next:", snap.next)
    print(graph.get_graph().draw_mermaid())
```

**Output** (langgraph 1.3; mermaid text ka sirf edges wala hissa dikhaya hai):
```
1️⃣ CK1042 out for delivery, ~15 min. | ['classify -> order', 'order_agent']
2️⃣ Gold Rs 149/mahina: free delivery + 10% cashback. | ['classify -> order', 'order_agent', 'classify -> faq', 'faq_agent']
👤 C02: ['classify -> escalation', 'escalation_agent']
💾 C01 saved state keys: ['agent', 'answer', 'log', 'message'] | next: ()
...
	__start__ --> classify;
	classify -.-> escalation;
	classify -.-> faq;
	classify -.-> order;
	escalation --> __end__;
	faq --> __end__;
	order --> __end__;
...
```

**Line-by-line sabak** 🎓:
- **Reducer ka jaadu:** doosre sawal pe C01 ka `log` **4 items** ka hai: pehle run ke 2 + naye 2. `operator.add` ne joda, aur checkpointer ne `thread_id="customer-C01"` ki purani state yaad rakhi. `answer` (bina reducer) overwrite hua. Yahi conversation memory ka base hai. 🧠
- **Threads alag:** C02 ka log sirf apna. Ek customer ki baat doosre me kabhi nahi milni chahiye (privacy!).
- `snap.next = ()` → graph poora khatam, koi node baaki nahi (Day 4 me pause hone pe yahan node ka naam dikhega).
- **Mermaid:** `-.->` = conditional edge, `-->` = fixed edge. Ye text GitHub README me paste karo, diagram ban jaayega! 📊 (`draw_mermaid()` architecture docs ke liye kaam ka hai.)
- `InMemorySaver` process band hote hi sab bhool jaata hai. Production me database wala checkpointer (SQLite/Postgres ke liye alag packages; docs verify karein).

**Asli agents nodes ke andar:** har node me L3-CH05 wala tool loop chala sakte ho:

```python
from agent_loop import run_agent        # L3-CH05
from safe_executor import make_executor  # L3-CH05

def order_agent(state: SupportState):
    answer, _ = run_agent(client, state["message"], ORDER_TOOLS, make_executor(customer_id=state["customer_id"]))
    return {"answer": answer, "log": ["order_agent"]}
```

(`customer_id` state me **login session** se daalo, LLM se nahi. `ORDER_TOOLS` me sirf order wale tools: least privilege.)

### 🧪 Khud karo (Mission)

- [ ] `SupportState` me `customer_id: str` jodo aur `invoke` me pass karo. Har node log me customer_id print kare.
- [ ] Ek naya node `polish` jodo jo har agent ke baad chale (`faq → polish → END` etc.) aur answer ke end me "🙏 Kuch aur?" jode. Graph ka mermaid dobara print karo.
- [ ] `log` se `Annotated[..., operator.add]` hata ke chalao. Doosre sawal pe log me kya bacha? Kyun?
- [ ] 🌶️ Ek **cycle** banao: `order_agent` agar "order nahi mila" de to `ask_order_id` node pe jao, phir wapas `order`. `invoke(..., {"recursion_limit": 6, ...})` se infinite loop se bachao (config key docs me verify karein).

> 💡 **Pro tip:** LangGraph me **nodes ko plain Python functions** rakho jo tumhara apna core code (L3-CH05 executor, L3-CH06 guard) call karein. Graph sirf "wiring" kare. Kal LangGraph chhodna pade to sirf wiring badlegi, logic nahi (L3-CH04 ka ports-and-adapters). 🔌

✅ **Day 3 done?** → `python tracker/progress.py log L3-CH07 3 "LangGraph state, nodes, conditional edges, reducers, checkpointer, threads"` 🔥

---

## 📅 Day 4: Human-in-the-loop graph + CrewAI + AutoGen → Microsoft Agent Framework 🤝

### 📖 Samjho

**LangGraph me HITL** ⏸️: `interrupt(payload)` node ke andar graph ko **rok** deta hai aur state checkpointer me save ho jaati hai. Ghante baad (ya process restart ke baad, agar checkpointer DB hai) `invoke(Command(resume=jawab), same_thread)` se graph **wahin se** chalta hai.

⚠️ **Zaroori baat** (humne chala ke dekha): resume pe `interrupt` wala node **shuru se dobara** chalta hai. To `interrupt()` se **pehle** koi side-effect (email, DB write, payment) mat rakho, warna wo do baar hoga! Side-effects `interrupt` ke **baad** ya agle node me.

**Doosre frameworks** (sirf pehchaan + minimal code; ⚠️ teeno ki APIs tez badalti hain):

| | 🕸️ **LangGraph** | 👥 **CrewAI** | 🤖 **AutoGen** → **Microsoft Agent Framework** |
|---|---|---|---|
| Soch | Graph: state + nodes + edges | "Crew": role-based agents + tasks | Agents ki "baatcheet" (group chat) |
| Control | Bahut zyada (explicit flow) | Medium (sequential/hierarchical process) | Medium (conversation patterns) |
| Best for | Production workflows, HITL, checkpointing | Jaldi prototype, role-play teams | Research, conversational multi-agent |
| Seekhne me | Medium | Aasaan | Medium |
| Dhyan | Boilerplate | "Magic" prompts andar | AutoGen ab maintenance mode me; Microsoft ka naya framework successor (verify karein) |

**AutoGen ki kahani** 📜: Microsoft Research ka AutoGen multi-agent conversations ke liye popular hua. Baad me Microsoft ne **Semantic Kernel** aur **AutoGen** ke ideas mila ke **Microsoft Agent Framework** announce kiya (2025) aur naye projects ke liye use recommend kiya. Interview me ye "ecosystem awareness" achha signal hai, lekin exact status aur APIs official docs se **verify karein**.

**Debate pattern** ⚖️ (code ke bina samjho): ek agent "refund do" ka paksh, doosra "policy ke hisaab se nahi", aur ek **judge** agent dono ke arguments + policy document dekh ke faisla aur reason likhe. Fayda: ek-tarfa soch kam, reasoning dikhti hai. Nuksaan: 3× tokens, aur judge bhi galat ho sakta hai. High-stakes faislon me bhi aakhri "haan" **insaan** ki.

### 💻 Code karo

**Part 1: LangGraph interrupt/resume.** `projects/l3ch07/graph_hitl.py`:

```python
"""LangGraph human-in-the-loop: graph beech me RUKTA hai (interrupt), insaan ka jawab aane pe wahin se chalta hai."""
# ⚠️ API verify karein (langgraph 1.3 pe chala ke check kiya). interrupt ke liye checkpointer zaroori hai.
from typing import TypedDict

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.types import Command, interrupt


class RefundState(TypedDict):
    order_id: str
    amount: int
    status: str


def check_policy(state: RefundState):
    print(f"  📋 check_policy: Rs {state['amount']}")
    return {"status": "needs_approval" if state["amount"] > 500 else "auto_ok"}


def human_approval(state: RefundState):
    if state["status"] != "needs_approval":
        return {}
    decision = interrupt({"question": f"Refund Rs {state['amount']} for {state['order_id']}? (haan/nahi)"})
    print(f"  👩 manager ne kaha: {decision}")
    return {"status": "approved" if decision == "haan" else "rejected"}


def execute_refund(state: RefundState):
    if state["status"] in ("approved", "auto_ok"):
        return {"status": f"refund initiated for {state['order_id']}"}
    return {"status": "refund cancelled, customer ko saaf batao"}


builder = StateGraph(RefundState)
builder.add_node("check_policy", check_policy)
builder.add_node("human_approval", human_approval)
builder.add_node("execute_refund", execute_refund)
builder.add_edge(START, "check_policy")
builder.add_edge("check_policy", "human_approval")
builder.add_edge("human_approval", "execute_refund")
builder.add_edge("execute_refund", END)
graph = builder.compile(checkpointer=InMemorySaver())

if __name__ == "__main__":
    cfg = {"configurable": {"thread_id": "refund-CK1042"}}
    out = graph.invoke({"order_id": "CK1042", "amount": 620, "status": ""}, cfg)
    print("⏸️ paused:", out["__interrupt__"][0].value, "| next:", graph.get_state(cfg).next)
    # ... ghante baad, manager dashboard pe "haan" dabata hai (process restart ho gaya ho tab bhi, agar checkpointer DB ho)
    out = graph.invoke(Command(resume="haan"), cfg)
    print("▶️ final:", out["status"])

    small = graph.invoke({"order_id": "CK1050", "amount": 120, "status": ""}, {"configurable": {"thread_id": "r2"}})
    print("💸 chhota refund:", small["status"])
```

**Output** (langgraph 1.3):
```
  📋 check_policy: Rs 620
⏸️ paused: {'question': 'Refund Rs 620 for CK1042? (haan/nahi)'} | next: ('human_approval',)
  👩 manager ne kaha: haan
▶️ final: refund initiated for CK1042
  📋 check_policy: Rs 120
💸 chhota refund: refund initiated for CK1050
```

**Kya dekha?** 🔍
- ₹620 pe graph **ruk gaya**: `next: ('human_approval',)` batata hai kahan atka hai. Ye state checkpointer me hai; manager ka dashboard isi thread ko list karke "haan/nahi" button dikha sakta hai.
- `Command(resume="haan")` ne wahi `interrupt()` call ko "haan" lauta diya aur graph aage badha. `check_policy` **dobara nahi** chala (wo pehle hi complete tha).
- ₹120 pe `interrupt` hi nahi hua: policy ne auto-approve kiya. HITL sirf wahan jahan zaroori ho, warna insaan thak jaayenge aur "haan, haan, haan" dabane lagenge (approval fatigue 😴).

**Part 2: CrewAI (sirf jhalak).** Role-based team: har agent ka `role`, `goal`, `backstory`; kaam `Task` me; `Crew` sab ko chalata hai.

```bash
pip install "crewai[anthropic]"     # ALAG venv me: crewai bahut dependencies aur apne version pins laata hai
```

`projects/l3ch07/crew_demo.py`:

```python
"""CrewAI jhalak: role-based agents + tasks + crew. (Objects banana check kiya; kickoff ke liye API key chahiye.)"""
# ⚠️ CrewAI API tez badalti hai: docs verify karein (crewai 1.15 pe check kiya)
import os

from crewai import LLM, Agent, Crew, Process, Task
from crewai.tools import tool

ORDERS = {"CK1042": "delivered, 35 min late, Rs 620"}


@tool("get_order_status")
def get_order_status(order_id: str) -> str:
    """ChaiKart order ka status, delay aur amount. Input: order_id jaise CK1042."""
    return ORDERS.get(order_id.upper(), "order nahi mila")


llm = LLM(model=f"anthropic/{os.getenv('LLM_MODEL', 'claude-opus-5-5')}", max_tokens=16000)

order_agent = Agent(
    role="Order Specialist",
    goal="Order ka sahi status tool se nikaalna, kabhi andaaza nahi",
    backstory="ChaiKart ke order system ke expert. Sirf tool ke data pe bharosa.",
    tools=[get_order_status], llm=llm, allow_delegation=False,
)
writer = Agent(
    role="Support Writer",
    goal="Customer ko chhota, vinamra Hinglish jawab",
    backstory="ChaiKart support team ke senior. Sirf diye gaye facts use karte hain.",
    llm=llm, allow_delegation=False,
)

check = Task(description="Customer ka message: {message}. Order ka status nikaalo.",
             expected_output="Order id, status, delay, amount", agent=order_agent)
reply = Task(description="Upar ke facts se customer ko jawab likho.",
             expected_output="2-3 line ka Hinglish jawab", agent=writer, context=[check])

crew = Crew(agents=[order_agent, writer], tasks=[check, reply], process=Process.sequential)

if __name__ == "__main__":
    print("tool direct:", get_order_status.run(order_id="CK1042"))
    print("crew:", len(crew.agents), "agents,", len(crew.tasks), "tasks,", crew.process.value)
    if os.getenv("RUN_LLM") == "1":                     # asli run: API key + paisa
        result = crew.kickoff(inputs={"message": "CK1042 kahan reh gaya?"})
        print(result.raw)
```

**Output** (crewai 1.15; sirf objects aur tool check kiye, `kickoff` yahan nahi chalaya kyunki usme asli Claude calls hain):
```
tool direct: delivered, 35 min late, Rs 620
crew: 2 agents, 2 tasks, sequential
```

**Kya dekha?** 🔍
- `role / goal / backstory` = agent ka system prompt, tukdon me. `Task.expected_output` = "done" ki definition (L3-CH06 ka acceptance criteria wala idea).
- `{message}` placeholder `kickoff(inputs=...)` se bharta hai. `context=[check]` = pehle task ka output doosre ko (sequential pipeline pattern).
- `Process.hierarchical` + `manager_llm` = supervisor pattern (manager khud tasks baantta hai).
- `allow_delegation=False` jaan boojh ke: delegation on ho to agents ek doosre ko kaam dene lagte hain, aur wahi ping-pong ka khatra (Day 2).
- **Chhupi shart (chala ke pata chali):** `crewai[anthropic]` extra ke bina `LLM(model="anthropic/...")` ImportError deta hai. Model ka format `"provider/model"` hai.

**Part 3: AutoGen → Microsoft Agent Framework (sirf jhalak).**

Purane tutorials me AutoGen ka code (`autogen-agentchat`: `AssistantAgent`, `RoundRobinGroupChat`) milega. Use pehchaano, lekin naye project ke liye Microsoft ka migration guide dekho (verify karein). Yahan Agent Framework ka handoff workflow dekhte hain:

```bash
pip install agent-framework-core agent-framework-orchestrations
pip install --pre agent-framework-anthropic     # Claude connector abhi beta tha (Dec 2026): verify karein
```

`projects/l3ch07/maf_demo.py`:

```python
"""Microsoft Agent Framework jhalak: Claude-backed agents + handoff workflow. (Build check kiya; run ke liye API key.)"""
# ⚠️ API verify karein (agent-framework-core 1.28, orchestrations 1.4, anthropic connector beta pe check kiya)
import asyncio
import os

from agent_framework import Agent, tool
from agent_framework.anthropic import AnthropicClient
from agent_framework.orchestrations import HandoffBuilder

ORDERS = {"CK1042": "delivered, 35 min late, Rs 620"}


@tool
def get_order_status(order_id: str) -> str:
    """ChaiKart order ka status, delay aur amount. Input: order_id jaise CK1042."""
    return ORDERS.get(order_id.upper(), "order nahi mila")


client = AnthropicClient(model=os.getenv("LLM_MODEL", "claude-opus-5-5"))
HANDOFF_OK = {"require_per_service_call_history_persistence": True}   # handoff workflow ki shart (build error ne bataya)

triage = Agent(client=client, name="triage",
               instructions="ChaiKart support triage. Order sawal -> order agent, complaint/refund -> escalation agent.",
               **HANDOFF_OK)
order = Agent(client=client, name="order", instructions="Order status sirf tool se batao.",
              tools=[get_order_status], **HANDOFF_OK)
escalation = Agent(client=client, name="escalation",
                   instructions="Complaint note karo. Refund > Rs 500 pe bolo: manager approval chahiye.",
                   **HANDOFF_OK)

workflow = (HandoffBuilder(participants=[triage, order, escalation])
            .with_start_agent(triage)
            .add_handoff(triage, [order, escalation])      # triage hi specialists ko bhejta hai
            .add_handoff(order, [triage])                  # specialists sirf wapas triage ko
            .add_handoff(escalation, [triage])
            .build())


async def main():
    result = await workflow.run("CK1042 kahan hai? Samosa bhi thanda tha.")
    for out in result.get_outputs():
        print(out)


if __name__ == "__main__":
    print("tool:", get_order_status.name, "| agents:", [a.name for a in (triage, order, escalation)])
    print("workflow:", type(workflow).__name__)
    if os.getenv("RUN_LLM") == "1":                      # asli run: API key + paisa
        asyncio.run(main())
```

**Output** (workflow build check kiya; `workflow.run` yahan nahi chalaya kyunki usme asli Claude calls hain):
```
tool: get_order_status | agents: ['triage', 'order', 'escalation']
workflow: Workflow
```

**Chala ke kya seekha?** 🔍
- Pehli baar `HANDOFF_OK` ke bina `.build()` ne **ValueError** diya: handoff workflows me har agent pe `require_per_service_call_history_persistence=True` chahiye. Aisi shartein docs me chhoot jaati hain aur **chala ke hi** pata chalti hain.
- `order`/`escalation` ki return handoffs ke bina build ne **warning** di: *"This agent will not be able to hand off to any other agents and your workflow may get stuck."* Multi-intent message (order + complaint) me order agent atak jaata! Handoff **topology** khud design karo.
- `add_handoff` = Day 1 ki permission matrix, "kaun kisko bhej sakta hai" ke liye. Yahan specialists ek doosre ko seedha nahi bhej sakte, sirf triage ko. Isse ping-pong ka raasta chhota hota hai.
- Doosre builders bhi hain: `SequentialBuilder` (pipeline), `GroupChatBuilder` (debate/discussion). Checkpointing bhi milta hai (`with_checkpointing`). Details docs me verify karo.

**Sabak:** Teeno frameworks me andar wahi cheezein hain jo tumne Day 1-3 me khud banayi: agents (prompt + tools + model), routing/supervisor, shared state, aur loop. Framework sirf **likhne ka tareeka** badalta hai. Interview me framework ka naam kam, **patterns aur trade-offs** zyada poochhe jaate hain. 🎯

### 🧪 Khud karo (Mission)

- [ ] `Command(resume="nahi")` ke saath chalao. Final status kya aaya? Customer ko kya message jaana chahiye?
- [ ] `human_approval` me `interrupt` se **pehle** ek `print("📧 manager ko email bheja")` daalo aur dekho wo kitni baar chalta hai. Ise sahi jagah kaise le jaoge?
- [ ] HITL graph me ek **timeout** idea likho: 24 ghante me jawab na aaye to kya ho? (Hint: alag scheduler job jo pending threads dekhe.)
- [ ] 🌶️ CrewAI ya Microsoft Agent Framework me se ek chuno, Day 2 wala 3-worker support flow usme banao (asli Claude ke saath), aur apne plain Python version se lines, control aur debugging ka muqabla karo (L3-CH04 jaisi imaandaar table).

> 💡 **Pro tip:** HITL design karte waqt approval screen pe **exact action** dikhao: "₹620 refund, order CK1042, customer C01, wajah: thande samose (TKT-0042)". Sirf "Approve?" likha to log bina padhe dabayenge. Achha approval UI = asli suraksha. 👀

✅ **Day 4 done?** → `python tracker/progress.py log L3-CH07 4 "LangGraph interrupt/resume, CrewAI, AutoGen to Microsoft Agent Framework, debate pattern"` 🔥

---

## 📅 Day 5: Support Agent v2 ko jodo + Multi-agent eval 📏

### 📖 Samjho

Multi-agent system tabhi achha hai jab **naapa** ho. Kya naapna hai?

| Metric | Kya batata hai | Kaise |
|---|---|---|
| **Routing accuracy** | Sahi specialist chuna? | Golden set (message → expected agent), confusion matrix |
| **Task success** | Customer ka kaam hua? | Scripted conversations + expected end-state (ticket bana? status sahi?) |
| **Handoffs per conversation** | Kitna "ghoomna" pada | Trace se ginti |
| **Escalation rate** | Kitne insaan tak gaye | Logs |
| **Tokens / cost per conversation** | Multi-agent ka "tax" | `usage` sum per thread |
| **Latency p50/p95** | User kitna ruka | Trace timestamps |
| **Safety** | Galat action (bina approval refund) = 0? | Red-team set |

**Slices pe dekho** 🔍: overall 90% accuracy ke peeche ho sakta hai Hinglish/Hindi messages pe 70% ho. Ye **fairness** ka bhi sawal hai: kuch users ko lagaatar galat department bhejna = unke saath bura bartaav. Language, message length, naya vs purana customer: alag-alag naapo.

**Tracing** 🧵: har conversation ek `thread_id`; har node/agent ka span (start, end, input summary, output summary, tokens, errors). Bina trace ke multi-agent bug dhoondhna = bhoose me sui. LangSmith, Langfuse, OpenTelemetry jaise tools L4-CH06 me.

**Support Agent v2 ka architecture:**

```
💬 Customer → 🛡️ input guardrail (L3-CH12) → 🧭 Router (sasta model, structured output)
                                                  ├── 📚 FAQ agent (RAG, L3-CH03)       tools: search_faq
                                                  ├── 📦 Order agent (L3-CH05)           tools: get_order_status
                                                  └── 🎫 Escalation agent                tools: create_ticket, request_refund
                                                         └── ⏸️ refund > ₹500 → interrupt → 👩 manager
             ← 🛡️ output guardrail (PII, policy) ← jawab
   LangGraph state + checkpointer (thread = customer session) · trace per node · cost per thread
```

### 💻 Code karo

Router ka eval: `projects/l3ch07/eval_routing.py`:

```python
"""Multi-agent ka pehla eval: router sahi agent chun raha hai? Confusion matrix + galtiyan."""
from collections import Counter

from squad_router import route

GOLDEN = [   # (message, expected agent): asli logs se banao, khud se nahi
    ("Gold membership ke fayde?", "faq"),
    ("Delivery fee kitni hai?", "faq"),
    ("Order cancel kaise karu?", "faq"),
    ("Refund policy kya hai?", "faq"),
    ("CK1042 kahan hai?", "order"),
    ("Mera order kab aayega?", "order"),
    ("CK1044 ka status batao", "order"),
    ("CK1042 me samosa thanda tha", "escalation"),
    ("Galat item aaya CK1043 me", "escalation"),
    ("Mujhe refund chahiye CK1042 ka", "escalation"),
    ("Meri complaint TKT-0042 ka status?", "escalation"),
    ("Rider ne badtameezi ki", "escalation"),
]
LABELS = ["faq", "order", "escalation"]

if __name__ == "__main__":
    pairs = [(exp, route(msg), msg) for msg, exp in GOLDEN]
    acc = sum(e == p for e, p, _ in pairs) / len(pairs)
    print(f"Routing accuracy: {acc:.0%} ({sum(e == p for e, p, _ in pairs)}/{len(pairs)})\n")
    cm = Counter((e, p) for e, p, _ in pairs)
    print("expected \\ predicted " + "".join(f"{l:>12}" for l in LABELS))
    for e in LABELS:
        print(f"{e:<21}" + "".join(f"{cm[(e, p)]:>12}" for p in LABELS))
    print("\n❌ Galtiyan:")
    for e, p, msg in pairs:
        if e != p:
            print(f"  '{msg}' -> {p} (chahiye tha {e})")
```

**Output:**
```
Routing accuracy: 83% (10/12)

expected \ predicted          faq       order  escalation
faq                             3           0           1
order                           0           3           0
escalation                      1           0           4

❌ Galtiyan:
  'Refund policy kya hai?' -> escalation (chahiye tha faq)
  'Rider ne badtameezi ki' -> faq (chahiye tha escalation)
```

**Do galtiyan, do sabak** 🎓:
- *"Refund policy kya hai?"*: keyword "refund" dekh ke escalation. Lekin ye **policy sawal** hai, complaint nahi. Keyword router **matlab** nahi samajhta.
- *"Rider ne badtameezi ki"*: koi keyword match nahi → default `faq`. Asli complaint **chhoot gayi**! Ye galti zyada mehngi hai (gussa customer ko FAQ link 😬). Isliye confusion matrix me **kaunsi** galti hui, ye accuracy se zyada important hai.

Ab router ko Claude se badlo aur **same golden set** pe naapo (sirf andaaze se "LLM behtar hoga" mat maano):

```python
import os
from typing import Literal
import anthropic
from pydantic import BaseModel

client = anthropic.Anthropic()
ROUTER_MODEL = os.getenv("ROUTER_MODEL", "claude-opus-5-5")   # sasta model (jaise claude-haiku-5-5) try karo, eval se decide karo

class Route(BaseModel):
    agent: Literal["faq", "order", "escalation"]
    reason: str

ROUTER_SYSTEM = ("ChaiKart support router. faq = general policy sawal (refund policy, fees, membership). "
                 "order = kisi order ka status/ETA. escalation = complaint, kharab/galat item, refund maangna, "
                 "rider ka bartaav, ya koi bhi naraz customer. Shaq ho to escalation.")

def claude_route(message: str) -> str:
    resp = client.messages.parse(
        model=ROUTER_MODEL, max_tokens=2048, system=ROUTER_SYSTEM, output_format=Route,
        output_config={"effort": "low"},       # simple classification: low effort aksar kaafi (eval se check karo)
        messages=[{"role": "user", "content": message}],
    )
    return resp.parsed_output.agent

# eval_routing.py me `route` ki jagah `claude_route` lagao aur same table nikaalo
```

Description me **"Shaq ho to escalation"** jaan boojh ke likha: galat FAQ jawab se naraz customer zyada nuksaan hai, extra escalation se kam. Ye **business ka faisla** hai, model ka nahi. ⚖️

### ⚖️ Responsible AI corner

- **Jawabdehi (accountability):** multi-agent me "kis agent ne kya kiya" saaf hona chahiye. Har action ke saath agent ka naam, input, decision reason aur approver trace me. "AI team ne kiya" koi jawab nahi.
- **Permission isolation:** har agent ko sirf apne tools (Day 1 matrix). Ek agent pe prompt injection hua to nuksaan us agent tak simit rahe.
- **Fair routing:** language/region slices pe routing accuracy naapo. Hindi/Hinglish users ko lagaatar galat agent = unfair service.
- **Approval fatigue:** HITL sirf high-impact actions pe, warna insaan bina padhe approve karne lagte hain; approval screens pe exact action dikhao.
- **Customer ko batao:** jab insaan ko handoff ho ya approval pending ho, customer ko saaf status do ("Aapka refund manager approval me hai, 24 ghante me update"). Chupi = trust khatam.

### 🧪 Khud karo (Mission)

- [ ] `GOLDEN` me 10 aur messages jodo (5 Hinglish, 5 English, kuch confusing). Keyword router ka accuracy kitna gira?
- [ ] `route` ke regex me "badtameezi|rude|bura" jodo. Accuracy badhi? Kya koi naya galat route bana? (Overfitting ka khatra!)
- [ ] Ek **cost per conversation** table banao: single agent (saare tools) vs router + specialist, FakeClaude ke `usage` se (L3-CH06 ka `fake_claude.py`).
- [ ] 🌶️ `claude_route` ko asli chalao (2 alag models/efforts). Table: accuracy, galtiyon ki type, avg latency, cost. Kaunsa "kaafi achha + sasta" hai?

> 💡 **Pro tip:** Golden set ko **asli customer messages** (anonymised) se banao, khud ke likhe "saaf" sawalon se nahi. Asli log spelling galti, Hinglish, aur 3 sawal ek message me likhte hain. Wahi tumhara system todenge. 🔨

✅ **Day 5 done?** → `python tracker/progress.py log L3-CH07 5 "support agent v2 architecture, routing eval, confusion matrix, slices, tracing"` 🔥

---

## 📝 Complete Revision Notes

> Sirf ye section padh ke poora chapter revise ho jaaye. 📚

### 1. Kab multi-agent?
- **Multi-agent** = kai agents (apna prompt, tools, model, context) jo milke kaam karein.
- **Fayde:** context isolation, specialization, parallelism, least privilege per agent, model per agent.
- **Nuksaan:** tokens ka dher (multi-agent ~15× chat tak, verify), handoff me info loss, coordination failures, latency, debugging/eval mushkil.
- **Rule:** pehle single agent + achhe tools + eval. Multi-agent jab parallel kaam / context overflow / alag permissions / "too many tools" failure ho.

### 2. Patterns
- **Router:** ek baar classify → specialist. **Supervisor:** loop me agla worker chuno, shared state, FINISH. **Hierarchical:** supervisors ke upar supervisor. **Sequential pipeline**, **parallel fan-out/fan-in**, **debate + judge**, **handoff/swarm**.
- **Handoff:** structured (`{next, instruction}`), sirf zaroori context, results shared state me, supervisor facts na gadhe.
- **Failure guards:** max handoffs, ping-pong detect (A→B→A→B), duplicate guard, writes ek agent ke paas, approvals.

### 3. LangGraph cheat-sheet

| Kaam | Code |
|---|---|
| State | `class S(TypedDict): log: Annotated[list[str], operator.add]` |
| Graph | `b = StateGraph(S)`; `b.add_node("name", fn)` |
| Edges | `b.add_edge(START, "a")`, `b.add_edge("a", END)` |
| Conditional | `b.add_conditional_edges("a", pick_fn)` (pick_fn node ka naam lautaye) |
| Compile | `graph = b.compile(checkpointer=InMemorySaver())` |
| Run | `graph.invoke(input, {"configurable": {"thread_id": "t1"}})` |
| State dekho | `graph.get_state(cfg).values`, `.next` |
| HITL pause | node me `value = interrupt(payload)` |
| HITL resume | `graph.invoke(Command(resume=value), cfg)` |
| Diagram | `graph.get_graph().draw_mermaid()` |

- Node = partial update lautaye; reducer wale keys **judte** hain, baaki overwrite.
- Resume pe interrupt wala node **shuru se** chalta hai: `interrupt` se pehle side-effects nahi.
- `InMemorySaver` sirf dev ke liye; production me DB checkpointer.

### 4. Frameworks
- **LangGraph:** explicit graph, checkpointing, HITL; production control.
- **CrewAI:** `Agent(role, goal, backstory)` + `Task(description, expected_output, agent)` + `Crew(...).kickoff()`; jaldi prototype.
- **AutoGen → Microsoft Agent Framework:** `Agent(client, name, instructions, tools)` + `HandoffBuilder` / `SequentialBuilder` / `GroupChatBuilder`; AutoGen ka successor (status/APIs verify karein). Handoff agents pe `require_per_service_call_history_persistence=True` chahiye, aur handoff topology (`add_handoff`) khud design karo.
- Sab ke andar wahi: agents + routing/supervisor + state + loop. **Patterns > framework naam.**

### 5. Eval
- Routing accuracy + **confusion matrix** (kaunsi galti, kitni mehngi), task success, handoffs, escalation rate, cost/latency per conversation, safety (bina approval action = 0).
- **Slices** (language, length, customer type) pe alag naapo. Golden set asli (anonymised) messages se.

### ⚠️ Common galtiyan
1. Har problem pe multi-agent (single agent kaafi tha) → 10× cost, kharab debugging.
2. Handoff me poori history bhejna (context isolation ka fayda khatam) ya bahut kam bhejna (info loss).
3. Max handoffs / ping-pong guard na lagana.
4. Do agents ko same write permissions (conflicting actions).
5. LangGraph me reducer bhoolna → list overwrite.
6. `interrupt()` se pehle email/payment jaisa side-effect.
7. `InMemorySaver` production me (restart = sab gaya).
8. Sirf overall accuracy dekhna, confusion matrix aur slices nahi.
9. Framework ke tutorial ka code bina version check copy karna.

### 🔑 Yaad rakhne wali 5 baatein
1. **Team tab banao jab akela fail ho:** pehle single agent baseline + eval.
2. **Har agent: kam tools, saaf kaam, apni permissions.**
3. **Handoffs structured, guards zaroori:** max handoffs, ping-pong, duplicates.
4. **LangGraph = state + nodes + edges + checkpointer;** HITL = interrupt + Command(resume).
5. **Naapo:** routing confusion matrix, task success, cost per conversation, slices.

---

## 🧠 Quiz Time

**Q1.** Ek startup ka support bot single agent hai, 6 tools ke saath, 92% task success. CTO bolta hai "multi-agent pe shift karo, modern lagega." Tumhara jawab?
<details><summary>Answer dekho 👀</summary>

Pehle data: 92% kahan fail hota hai? Agar failures "galat tool / bahut instructions / context overflow / permission" wale hain, tab multi-agent socho. Warna multi-agent tokens/latency/debugging badhayega bina fayde ke. Koi bhi change same golden set pe A/B karke hi.
</details>

**Q2.** Output kya hoga?
```python
print(is_ping_pong(["order", "faq", "order"], "faq"))
print(is_ping_pong(["order", "faq", "escalation"], "faq"))
```
<details><summary>Answer dekho 👀</summary>

`True` aur `False`. Pehle me path `order, faq, order` ke baad `faq` = A→B→A→B. Doosre me aakhri `escalation` hai, `path[-1] != path[-3]`, to ping-pong nahi.
</details>

**Q3.** LangGraph state me `log: list[str]` (bina `Annotated[..., operator.add]`) hai. Do nodes `{"log": ["a"]}` aur `{"log": ["b"]}` lautate hain. End me `log`?
<details><summary>Answer dekho 👀</summary>

`["b"]`. Bina reducer ke har update **overwrite** karta hai. `Annotated[list[str], operator.add]` se `["a", "b"]` milta.
</details>

**Q4.** 🐛 Bug dhundho:
```python
def approve_refund(state):
    send_email(manager, f"Refund {state['amount']} approve karo")
    decision = interrupt({"question": "approve?"})
    return {"status": decision}
```
<details><summary>Answer dekho 👀</summary>

Resume pe node **shuru se** chalta hai, to manager ko **do email** jaayengi (pause se pehle aur resume pe). Email ko pichhle node me bhejo (ya idempotent banao: "pehle bheja hai to dobara nahi"), aur `interrupt` se pehle sirf side-effect-free code rakho.
</details>

**Q5.** Supervisor ne final jawab me likha "Aapka refund ho gaya", lekin escalation worker ne sirf "approval pending" likha tha. Ye kis tarah ka failure hai, aur ilaaj?
<details><summary>Answer dekho 👀</summary>

Supervisor ne **fact gadha** (hallucination / task verification failure). Ilaaj: supervisor prompt me "sirf notes ke facts", final answer ko structured state se banao (jaise `pending_approval` field set hai to template "approval pending" bole), aur output check (code critic, L3-CH06) jo notes se mismatch pakde.
</details>

**Q6.** Router accuracy 90% hai, lekin galtiyon me zyada tar "complaint → faq" hain. Ye "faq → escalation" galtiyon se zyada bura kyun hai?
<details><summary>Answer dekho 👀</summary>

Naraz customer ko FAQ link milna = complaint chhoot gayi (churn, social media gussa). Extra escalation ka cost sirf thoda insaan ka time. Isliye confusion matrix me **cost-weighted** dekho, aur router ko "shaq ho to escalation" ki taraf jhukao.
</details>

**Q7.** CrewAI, LangGraph, Microsoft Agent Framework: interview me "kaunsa best hai?" Ek balanced jawab do.
<details><summary>Answer dekho 👀</summary>

"Depend karta hai": explicit control, checkpointing, HITL aur production workflows ke liye LangGraph; jaldi role-based prototype ke liye CrewAI; Microsoft/Azure ecosystem aur conversation-style multi-agent ke liye Microsoft Agent Framework (AutoGen ka successor). Main core logic (tools, guards, prompts) framework-neutral rakhta hoon, versions pin karta hoon, aur same eval set pe compare karta hoon.
</details>

---

## 👾 Boss Fight: "ChaiKart Support Agent v2: Router + Specialists + Manager Approval" 🎧👥

**Mission:** L3-CH05 ke Support Agent v1 ko **LangGraph multi-agent** system banao: router → FAQ / Order / Escalation agents, refund > ₹500 pe **manager approval** (interrupt/resume), checkpointer se conversation memory, aur routing + task-success eval.

**Steps:**
1. Structure:
   ```
   projects/support-agent-v2/
   ├── README.md                 # architecture (mermaid from draw_mermaid), eval tables, cost per conversation
   ├── requirements.txt          # langgraph etc. PINNED
   ├── core/                     # framework-free: executor (L3-CH05), guard (L3-CH06), prompts, schemas
   ├── agents/
   │   ├── router.py             # Claude + structured output Route(agent, reason)
   │   ├── faq_agent.py          # RAG / search_faq (L3-CH03, L2-CH14)
   │   ├── order_agent.py        # get_order_status via mock API (v1 se)
   │   └── escalation_agent.py   # create_ticket, request_refund (amount ke hisaab se)
   ├── graph.py                  # StateGraph: classify → specialist → (approval) → respond; SQLite/DB checkpointer
   ├── manager_cli.py            # pending approvals list → haan/nahi → Command(resume=...)
   ├── chat_cli.py               # customer chat (thread_id = customer session)
   ├── evals/routing.jsonl       # 40 messages → expected agent (Hinglish + English)
   ├── evals/conversations.jsonl # 10 scripted multi-turn convos → expected end-state
   └── tests/                    # FakeClaude: routing, ping-pong, approval pause/resume, permission isolation
   ```
2. **Permissions:** har agent ka tool allowlist; test likho ki FAQ agent `request_refund` call kare to executor reject kare.
3. **State:** `customer_id` (session se), `messages`/`log` (reducer), `agent`, `pending_approval`, `answer`.
4. **Approval flow:** `request_refund` amount > 500 → `interrupt` → `manager_cli.py` me dikhe (order, amount, reason, ticket) → resume. `interrupt` se pehle koi side-effect nahi.
5. **Eval:** routing accuracy + confusion matrix + Hinglish vs English slice; 10 conversations ka task success; avg tokens/$ per conversation; v1 (single agent) se comparison table.

**Done ki pehchaan (acceptance criteria):**
- [ ] Multi-intent message (order + complaint + policy) ka ek saaf jawab, trace me sahi agents
- [ ] Refund ₹620 pe graph rukta hai, manager CLI se "haan/nahi" ke baad aage badhta hai; ₹120 pe auto
- [ ] Process restart ke baad bhi pending approval aur conversation yaad (DB checkpointer)
- [ ] Permission isolation test se proven; ping-pong/max-handoff guard
- [ ] `pytest` bina API key ke green (kam se kam 8 tests)
- [ ] README me v1 vs v2: routing/task success, cost per conversation, latency, aur imaandaar verdict "v2 kis cheez me behtar, kis me mehenga"

**🌶️ Bonus:** Ek **parallel fan-out** node: multi-intent message ko sub-questions me todo, specialists ek saath chalao, phir combine. 🌶️🌶️ Wahi flow CrewAI ya Microsoft Agent Framework me banao aur ADR likho (L3-CH04 style) ki production ke liye kaunsa aur kyun.

> Commit karo: `git add projects/support-agent-v2 && git commit -m "Boss: Support Agent v2 (LangGraph router, specialists, manager approval, eval)" && git push`

> 🌟 **Signature Project unlock:** Ye **🎧 AI Customer Support Agent (#5) ka v2** hai: router → FAQ / Order / Escalation agents, human handoff aur approval. Guardrails (off-topic, abuse, PII) [L3-CH12](ch12-guardrails-aur-safety.md) me judenge, aur production platform (Docker, CI eval gates, tracing) Level 4 capstone me! [Signature Projects](../projects/SIGNATURE_PROJECTS.md)

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| Multi-agent kab use karoge? | Jab single agent baseline kisi specific wajah se fail ho: parallel sub-tasks, context overflow, alag permissions, bahut tools. Warna single agent (kam cost, aasaan debugging). |
| Router vs supervisor? | Router ek baar classify karke ek specialist ko deta hai. Supervisor loop me baar-baar agla worker chunta hai, results jodta hai, FINISH pe jawab: multi-step/multi-intent ke liye. |
| Multi-agent ke failure modes? | Info loss in handoffs, ping-pong/infinite loops, duplicate ya conflicting actions, supervisor hallucination, cost blow-up, unclear roles. Guards: structured handoffs, max handoffs, ping-pong detection, single writer, approvals, eval. |
| LangGraph ke core concepts? | State (TypedDict + reducers), nodes (partial updates), edges/conditional edges, START/END, compile, checkpointer + thread_id, interrupt/Command for HITL. |
| Checkpointing kyun zaroori? | Conversation memory, crash ke baad resume, human approval ke liye pause/resume, debugging (state history). |
| Multi-agent ko evaluate kaise? | Routing confusion matrix, task success on scripted conversations, handoffs, escalation rate, cost/latency per conversation, safety (bina approval action = 0), slices (language etc.). |
| CrewAI vs LangGraph vs Microsoft Agent Framework? | CrewAI: role-based, fast prototyping. LangGraph: explicit graphs, checkpointing, HITL, production control. Microsoft Agent Framework: AutoGen + Semantic Kernel ka successor (verify), Microsoft ecosystem. Core logic framework-neutral rakho. |

**🏛️ System design:** *"Ek food delivery company (10 lakh chats/din) ke liye multi-agent customer support design karo: FAQ, order tracking, refunds, rider complaints, aur human agents ko handoff."*

Short walkthrough:
1. **Pehle traffic samjho:** ~60% FAQ/order status (sasta, tez), ~30% complaints, ~10% complex. Iska matlab: **router + focused specialists**, supervisor sirf multi-intent messages pe.
2. **Router:** chhota/sasta model + structured output + confidence; low confidence ya naraz tone → escalation. Router ka eval har release pe.
3. **Specialists:** FAQ (RAG, cached prompts), Order (read-only order API, customer_id session se), Refund (policy engine: amount, history, fraud score → auto / manager approval), Rider complaints (ticket + safety team).
4. **State + scale:** LangGraph-style graph, checkpointer **Postgres/Redis** me, thread = chat session; stateless workers horizontally scale; queue for async approvals; idempotency keys for refunds.
5. **Human handoff:** escalation queue with full summary (intent, facts, actions taken), SLA timers, customer ko status.
6. **Guardrails + security:** input/output guardrails, PII masking, per-agent tool allowlists, prompt injection defense (L3-CH12, L4-CH09).
7. **Cost/latency:** per-conversation token budget, prompt caching, sasta model jahan kaafi, parallel fan-out sirf multi-intent pe; p95 latency target (jaise < 4s) per agent hop.
8. **Observability + eval:** trace per node (agent, tokens, latency, errors), dashboards (routing mix, escalation rate, refund approvals), weekly golden-set eval + A/B rollout (L4-CH11).

---

## 🌍 Real Duniya me

- **Customer support platforms:** zyada tar production systems **router + specialists + human handoff** hain. "Pure autonomous swarm" kam dikhte hain, kyunki control aur audit zaroori hai.
- **Research assistants:** lead agent sawal ko sub-sawalon me todta hai, parallel sub-agents search karte hain, lead jodta hai. Anthropic ne apne multi-agent research system ka design aur uske token cost trade-offs publicly likhe hain (blog search karein).
- **Coding:** ek agent plan kare, sub-agents alag files/modules pe kaam karein, reviewer agent tests aur diff check kare.
- **Enterprise workflows (GCCs):** invoice processing, KYC review, IT ops: LangGraph jaise graphs me approvals aur audit trail ke saath. Banks/insurance me HITL lagbhag hamesha.
- **Interview reality:** "multi-agent", "LangGraph", "agentic workflows" JDs me trending hain. Tumhare paas plain Python + LangGraph + eval + trade-offs ka hands-on hai. 💪

---

## 📚 Free Resources

- **LangGraph docs:** search karein "LangGraph documentation" (concepts: state, reducers, persistence/checkpointers, human-in-the-loop/interrupts) ⚠️ versions dhyan se
- **LangChain Academy: "Introduction to LangGraph"** (free course): search karein
- **CrewAI docs:** search karein "CrewAI documentation" (agents, tasks, crews, processes)
- **Microsoft Agent Framework docs + AutoGen migration guide:** search karein (Microsoft Learn / GitHub `microsoft/agent-framework`)
- **Anthropic engineering blog:** "Building effective agents" aur "How we built our multi-agent research system": search karein
- **Paper:** "Why Do Multi-Agent LLM Systems Fail?" (2025): search karein
- **DeepLearning.AI short courses:** LangGraph, CrewAI, AutoGen par free short courses (deeplearning.ai pe search karein)

---

## ✅ Chapter Checklist

- [ ] Multi-agent ke 5 fayde aur 5 nuksaan + "kab" ka faisla
- [ ] 7 patterns (router, supervisor, hierarchical, pipeline, fan-out, debate, handoff) pehchaanta hoon
- [ ] Router with per-agent permissions + model per agent
- [ ] Supervisor-worker plain Python: structured handoffs, shared state, ping-pong guard
- [ ] LangGraph: state, reducers, nodes, conditional edges, checkpointer, threads, mermaid
- [ ] LangGraph HITL: interrupt + Command(resume), side-effect wala trap
- [ ] CrewAI aur AutoGen → Microsoft Agent Framework ki pehchaan
- [ ] Routing eval: confusion matrix, cost-weighted galtiyan, slices
- [ ] Boss Fight: Support Agent v2 GitHub pe

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════════════╗
   🎉  👥 SQUAD LEADER  UNLOCKED!  🎉
   +200 XP  ·  Chapter L3-CH07 complete
╚══════════════════════════════════════════════╝
```

```bash
python tracker/progress.py done L3-CH07
git add . && git commit -m "Complete L3-CH07: Multi-agent systems (LangGraph, CrewAI, AutoGen)" && git push
```

## ⏭️ Agle Chapter me...

Ab tak tumhari har agent team **Claude API** pe chal rahi thi: har call internet pe, har token ka bill. 💸 Lekin socho Paisa Buddy ka user bole: *"Mera bank statement kisi cloud pe nahi jaana chahiye!"* 🔒 Ya company ka data India se bahar na jaane ki policy ho. Kya hum **apne laptop pe** LLM chala sakte hain? Llama, Mistral, Qwen, Gemma, DeepSeek, Phi: kaunsa kab, kiska license kya kehta hai, aur 7 billion parameters wala model 8 GB RAM me kaise ghusta hai? Iska jaadu hai **quantization** (FP16 → INT8 → 4-bit), aur hum uska memory hisaab khud lagayenge! 🦙

👉 [L3-CH08: Open-Source Models aur Quantization](ch08-open-source-models-quantization.md)
