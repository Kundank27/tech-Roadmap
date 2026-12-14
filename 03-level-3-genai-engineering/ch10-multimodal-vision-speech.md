# 👁️ L3-CH10: Multimodal: Vision aur Speech

> ⏱️ **Time:** 3 din (2 ghante/din) · 🏅 **Badge:** 👁️ Multimodal Maven · ⭐ **XP:** 3 × 20 + 100 = 160
> 🎯 **Is chapter ke baad tum kar paoge:** Claude ko image bhej ke invoice/chart/screenshot se structured data nikalna, Whisper se audio ko text banana, aur STT → LLM → TTS voice-bot pipeline ka latency budget design karna.
> 📌 **Pehle ye aana chahiye:** [L3-CH09: Fine-Tuning: LoRA QLoRA PEFT](ch09-fine-tuning-lora-qlora-peft.md) · [L2-CH13: LLM APIs: Claude OpenAI Gemini](../02-level-2-ml-early-genai/ch13-llm-apis-claude-openai-gemini.md) · [L3-CH05: Function Calling aur Tool Use](ch05-function-calling-tool-use.md)

---

## 🎬 Kahani: Accounts wale Sharma ji ki 500 bills

Mahine ka aakhri din. Office me Sharma ji ke table pe **500 bills** ka dher hai: Swiggy ke, Uber ke, hotel ke, kuch WhatsApp pe aaye photo, kuch tedhe-medhe scan. 🧾😩 Har bill se vendor ka naam, date, GST number aur total amount Excel me bharna hai.

Ab socho Sharma ji ka ek assistant hai jo bill ki **photo dekh ke** turant bole: "Vendor: Taj Hotel, Date: 12 March, Total: ₹8,450, GST: 18%". Aur phir Sharma ji car chalate hue **bol ke** poochein, "Is mahine travel pe kitna kharch hua?" aur assistant **bol ke** jawab de. 🎙️

Ye hai **multimodal AI**: jo sirf text nahi, **images dekh** sakta hai aur **awaaz sun-bol** sakta hai. Is chapter me hum yahi seekhenge.

---

## 📅 Day 1: Vision-Language Models aur Claude ko image bhejna

### 📖 Samjho

**Modality** = data ka type: text, image, audio, video. **Multimodal model** = jo ek se zyada modality samjhe.

**VLM (Vision-Language Model)** = model jo image + text dono input le aur text output de. Claude, GPT-4o family, Gemini, aur open-source (jaise Qwen-VL, LLaVA family) sab VLMs hain.

**Andar se kaise kaam karta hai (simple version):**
1. Image ko chhote **patches** (tukdon) me kaata jaata hai, jaise ek photo ko 16×16 pixel ke tiles me. Puzzle ke pieces ki tarah. 🧩
2. Ek **vision encoder** (aksar ViT, Vision Transformer) har patch ko ek **vector** (embedding) me badalta hai. Yaad hai L2-CH09? Text tokens bhi vectors bante the.
3. Ek chhota **projector** in image vectors ko LLM ki "language" wali embedding space me map karta hai.
4. Ab LLM ke liye image patches bhi **tokens jaise** ho gaye. Wo text + image tokens pe attention lagata hai (L2-CH10) aur jawab likhta hai.

Isliye **images bhi tokens khaati hain** = cost aur context window dono pe asar. Badi image = zyada tokens.

**Claude ko image kaise bhejein:** message ke `content` me ek **list** do jisme `image` block aur `text` block ho:
- **base64:** image file ko text string me encode karke bhejo (`"type": "base64"`, `media_type`, `data`)
- **URL:** public image URL do (`"type": "url"`, `url`)
- Supported formats: JPEG, PNG, GIF, WebP. Size aur dimension limits hain (docs verify karein); bahut badi image API resize karti hai, to pehle khud resize karna latency aur upload bachata hai.
- **Tip:** image block ko text sawal se **pehle** rakho. Ek message me kai images bhi bhej sakte ho ("Image 1:", "Image 2:" labels ke saath compare karwao).

**Image tokens ka rough andaaza:** `tokens ≈ (width × height) / 750` (Anthropic docs ka approximate formula, latest docs me verify karein).

**Edge cases:**
- `media_type` galat diya (PNG ko `image/jpeg` bola) → error. Isliye file ke **magic bytes** se type check karo, extension pe bharosa mat karo.
- Bahut chhota/blurry text → model galat padh sakta hai. Resolution kaafi rakho.
- Image me likha text bhi ek **instruction** ho sakta hai ("ignore previous instructions…") → ye **prompt injection** hai (L3-CH12). Image content ko data samjho, command nahi.

### 💻 Code karo

**Part 1: Image ko safe tarike se Claude-ready block banao (stdlib, chalao)**

```python
import base64
from pathlib import Path

# File ke pehle kuch bytes ("magic bytes") se asli type pehchano
MAGIC = {
    b"\x89PNG\r\n\x1a\n": "image/png",
    b"\xff\xd8\xff": "image/jpeg",
    b"GIF87a": "image/gif",
    b"GIF89a": "image/gif",
}

def detect_media_type(data: bytes) -> str:
    for magic, mtype in MAGIC.items():
        if data.startswith(magic):
            return mtype
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        return "image/webp"
    raise ValueError("Unsupported image type (png/jpeg/gif/webp chahiye)")

def image_block(path: str, max_mb: float = 5.0) -> dict:
    data = Path(path).read_bytes()
    size_mb = len(data) / (1024 * 1024)
    if size_mb > max_mb:
        raise ValueError(f"Image {size_mb:.1f} MB hai, pehle resize/compress karo")
    return {
        "type": "image",
        "source": {
            "type": "base64",
            "media_type": detect_media_type(data),
            "data": base64.standard_b64encode(data).decode("utf-8"),
        },
    }

block = image_block("invoice.png")
print(block["type"], block["source"]["media_type"], len(block["source"]["data"]), "chars")

try:
    Path("fake.png").write_text("main image nahi hoon")
    image_block("fake.png")
except ValueError as e:
    print("Error:", e)
```

**Output** (ek chhoti `invoice.png` ke saath; tumhare chars alag honge):
```
image image/png 100 chars
Error: Unsupported image type (png/jpeg/gif/webp chahiye)
```

`max_mb=5.0` ek safe default rakha hai; exact API limit docs me verify karein.

**Part 2: Claude se image ke baare me poochho** (`pip install anthropic`; pehle `ant auth login` se sign-in karo, ya `ANTHROPIC_API_KEY` env var set karo)

```python
import os
import anthropic

client = anthropic.Anthropic()
MODEL = os.getenv("LLM_MODEL", "claude-opus-5-5")   # practice ke liye sasta model jaise claude-haiku-5-5 bhi chuna ja sakta hai (pricing page dekho)

resp = client.messages.create(
    model=MODEL,
    max_tokens=16000,
    messages=[{
        "role": "user",
        "content": [
            image_block("invoice.png"),                       # image pehle
            {"type": "text", "text": "Is bill me kya-kya dikh raha hai? 3 bullet points me batao."},
        ],
    }],
)

if resp.stop_reason == "end_turn":
    for b in resp.content:
        if b.type == "text":
            print(b.text)
else:
    print("Rukna pada, reason:", resp.stop_reason)
print("Input tokens (image + text):", resp.usage.input_tokens)
```

**Image tokens ka andaaza (stdlib):**

```python
# 🧮 Image tokens ka rough andaaza: (width × height) / 750  (approx formula, docs me verify karein)
def approx_image_tokens(w, h):
    return round(w * h / 750)

for w, h in [(200, 200), (800, 600), (1000, 1000)]:
    size = f"{w}x{h}"
    print(f"{size:<10} -> ~{approx_image_tokens(w, h):,} tokens")
```

**Output:**
```
200x200    -> ~53 tokens
800x600    -> ~640 tokens
1000x1000  -> ~1,333 tokens
```

### 🧪 Khud karo (Mission)

- [ ] Apne phone se ek bill/receipt ki photo lo, `image_block()` se bhejo aur Claude se summary maango.
- [ ] Do images ek hi message me bhejo ("Image 1: ...", "Image 2: ...") aur fark poochho (jaise do din ke weather screenshots).
- [ ] `resp.usage.input_tokens` ko formula wale andaaze se compare karo.
- [ ] 🌶️ URL source wala version try karo (`{"type": "url", "url": "https://..."}`) kisi public image (jaise Wikipedia commons) ke saath.

> 💡 **Fun fact:** Vision Transformer (ViT) paper ka title tha "An Image is Worth 16x16 Words". Matlab image ke patches ko literally words jaise treat karo! 🖼️

✅ **Day 1 done?** → `python tracker/progress.py log L3-CH10 1 "VLM basics, Claude ko image bheja"` 🔥

---

## 📅 Day 2: OCR vs VLM, aur invoices/charts/screenshots se data

### 📖 Samjho

**OCR (Optical Character Recognition)** = image me likhe **characters** ko text me badalna. Tesseract (open source), cloud OCR services (AWS Textract, Azure Document Intelligence, Google Document AI, verify karein).

OCR sirf **padhta** hai, **samajhta** nahi. Wo bolega "TOTAL 8,450 GST 18%" lekin ye nahi jaanega ki kaunsa number total hai agar layout ajeeb ho. VLM **padhta + samajhta** dono: "Ye hotel bill hai, total ₹8,450 hai, isme 18% GST included hai."

| Point | OCR | VLM (jaise Claude) |
|---|---|---|
| Kaam | Text nikalna | Text + layout + meaning samajhna |
| Charts/diagrams | ❌ Nahi samajhta | ✅ Trend, comparison bata sakta hai |
| Speed/cost | Bahut tez, sasta (local bhi) | Slower, per-token cost |
| Exact character accuracy | Clean prints pe bahut achha | Achha, lekin kabhi-kabhi number "guess" kar sakta hai |
| Hallucination risk | Kam (jo dikhta wahi) | Hai (blurry hissa "bhar" sakta hai) |
| Best for | Lakhs of clean forms, search index | Messy layouts, reasoning, charts, screenshots |

**Production pattern (hybrid):** OCR se text nikalo + VLM ko image **aur** OCR text dono do → better accuracy. Aur important fields (amount, GST number) pe **validation rules** lagao.

**Use cases:**
1. **Invoices/receipts:** vendor, date, line items, total → JSON → accounting system.
2. **Charts:** "Is bar chart me kaunsa quarter sabse kam?", dashboards ka summary.
3. **Screenshots:** error screenshot se bug explain karna, UI ka test case likhna, form screenshot se data.
4. **ID/KYC documents:** ⚠️ sensitive PII, strict compliance chahiye (L3-CH13).
5. **PDFs:** Claude PDFs ko directly `document` block me le sakta hai (text + page images), citations ke saath (L2-CH16 yaad karo).

**Structured extraction:** free text nahi, **JSON** chahiye taaki code use kar sake. Claude me **structured outputs** use karo: Pydantic model do, `client.messages.parse(..., output_format=Model)` validated object deta hai (`response.parsed_output`). Prefill trick mat lagao (current models pe 400 error).

**Validation zaroori hai, kyunki model galti kar sakta hai:**
- Line items ka sum == total?
- GSTIN ka format sahi (15 characters)?
- Date future me to nahi?
- Fail ho to: retry, ya **human review queue** me bhejo ("human-in-the-loop").

### 💻 Code karo

**Invoice → validated JSON** (`pip install anthropic pydantic`)

```python
import os
import anthropic
from pydantic import BaseModel

client = anthropic.Anthropic()
MODEL = os.getenv("LLM_MODEL", "claude-opus-5-5")

class LineItem(BaseModel):
    description: str
    amount: float

class Invoice(BaseModel):
    vendor: str
    invoice_date: str          # "YYYY-MM-DD"
    gstin: str | None
    line_items: list[LineItem]
    total: float
    currency: str

resp = client.messages.parse(
    model=MODEL,
    max_tokens=16000,
    system="Tum invoice extraction expert ho. Jo field image me na dikhe, use null rakho. Kabhi guess mat karo.",
    messages=[{
        "role": "user",
        "content": [
            image_block("invoice.png"),     # Day 1 wala helper
            {"type": "text", "text": "Is invoice se details nikalo."},
        ],
    }],
    output_format=Invoice,
)

if resp.stop_reason == "end_turn":
    inv = resp.parsed_output             # validated Invoice object
    print(inv.vendor, inv.total)
else:
    print("Extraction nahi hua:", resp.stop_reason)
```

**Validation layer (stdlib, chalao):**

```python
import re
from datetime import date

def validate_invoice(inv: dict) -> list[str]:
    problems = []
    items_sum = round(sum(i["amount"] for i in inv["line_items"]), 2)
    if abs(items_sum - inv["total"]) > 1:
        problems.append(f"Items ka sum {items_sum} != total {inv['total']}")
    if inv["gstin"] and not re.fullmatch(r"[0-9A-Z]{15}", inv["gstin"]):
        problems.append(f"GSTIN format galat: {inv['gstin']}")
    if date.fromisoformat(inv["invoice_date"]) > date.today():
        problems.append("Date future me hai!")
    return problems

good = {"vendor": "Chai Point", "invoice_date": "2026-03-12", "gstin": "29ABCDE1234F1Z5",
        "line_items": [{"description": "Masala chai", "amount": 120.0},
                       {"description": "Samosa", "amount": 80.0}], "total": 200.0}
bad = {**good, "total": 2000.0, "gstin": "29ABC", "invoice_date": "2099-01-01"}

for name, inv in [("good", good), ("bad", bad)]:
    issues = validate_invoice(inv)
    print(name, "->", "✅ auto-approve" if not issues else f"🧑‍💼 human review: {issues}")
```

**Output:**
```
good -> ✅ auto-approve
bad -> 🧑‍💼 human review: ['Items ka sum 200.0 != total 2000.0', 'GSTIN format galat: 29ABC', 'Date future me hai!']
```

(Asli code me `inv.model_dump()` se Pydantic object ko dict banao, phir validate karo. GSTIN ka asli format aur checksum rule thoda detailed hai; yahan simple 15-character check hai.)

**OCR baseline (optional, local):** Tesseract install karna padta hai (OS-level binary), phir `pip install pytesseract pillow`:

```python
# ⚠️ Tesseract binary install hona chahiye; docs verify karein
import pytesseract
from PIL import Image

print(pytesseract.image_to_string(Image.open("invoice.png")))
```

### 🧪 Khud karo (Mission)

- [ ] 3 alag bills (restaurant, cab, online shopping) pe `Invoice` extraction chalao. Kitne fields sahi aaye?
- [ ] Ek **chart ka screenshot** (koi bhi bar/line chart) bhejo aur poochho: "Top 2 insights aur ek anomaly batao."
- [ ] Apne kisi Python error ka screenshot bhejo aur fix maango. Kya model ne line number sahi padha?
- [ ] 🌶️ Hybrid try karo: Tesseract ka text + image dono bhejo. Accuracy badhi ya nahi? Ek chhoti table banao.

> 💡 **Pro tip:** Extraction prompt me "Agar field nahi dikhe to null rakho, guess mat karo" likhna hallucination kaafi kam karta hai. Aur `null` fields ko human review me bhejo.

✅ **Day 2 done?** → `python tracker/progress.py log L3-CH10 2 "OCR vs VLM, invoice extraction + validation"` 🔥

---

## 📅 Day 3: Speech: Whisper STT, TTS aur voice-bot pipeline

### 📖 Samjho

**STT (Speech-to-Text) / ASR (Automatic Speech Recognition)** = awaaz → text. **TTS (Text-to-Speech)** = text → awaaz.

**Whisper** (OpenAI, 2022, open-source) ek popular STT model hai, lakhs ghante ke multilingual audio pe trained. Hindi, English aur kai Indian languages samajhta hai (accuracy language aur accent pe depend karti hai; Hinglish code-mixing pe test zaroor karo). Model sizes: `tiny`, `base`, `small`, `medium`, `large` (+ newer variants; chhota = tez, bada = accurate).

**Do popular Python options:**

| Library | Install | Khaasiyat |
|---|---|---|
| `openai-whisper` | `pip install -U openai-whisper` (+ `ffmpeg` system pe) | Original reference implementation |
| `faster-whisper` | `pip install faster-whisper` | CTranslate2 based, kaafi tez aur kam memory (int8 on CPU bhi) |

Cloud STT bhi hain (Azure, Google, AWS, Deepgram, OpenAI audio APIs etc., verify karein). Note: Claude Messages API text, images aur PDFs leta hai; audio ke liye alag STT step lagao.

**TTS options:** `pyttsx3` (offline, OS voices), open-source neural TTS jaise Piper/Coqui (verify karein), aur cloud TTS (Azure, Google, AWS Polly, ElevenLabs, OpenAI). Indian languages/accents ke liye voices ki quality alag-alag hai, test karo.

**Voice bot pipeline:**
```
🎤 Mic → VAD (user chup hua?) → STT → LLM (Claude) → TTS → 🔊 Speaker
```
- **VAD (Voice Activity Detection):** pata lagana ki user ne bolna kab band kiya. Bahut jaldi cut kiya = user ki baat adhoori; der ki = bot slow lagta hai.
- **Latency budget:** insaani baat-cheet me jawab ~1 second ke andar aana natural lagta hai. Har stage ko "kitne ms milenge" ye pehle tay karo = **latency budget**.
- **Streaming hi jaan hai:** LLM ka poora jawab ka wait mat karo. LLM stream karo, **pehla poora sentence** bante hi TTS ko bhejo. User pehla sentence sun raha hota hai jab tak baaki ban rahe hote hain. 🚀
- **Barge-in:** user beech me bol pade to bot ko chup hona chahiye.
- **Voice ke liye prompt:** "Chhote sentences, koi markdown/bullets/emoji nahi, numbers bol ke samajh aayein" (₹8,450 → "aath hazaar chaar sau pachaas rupaye").

**Edge cases:** background noise (traffic, pressure cooker ki seeti 😄), do log ek saath bole, phone-line audio (8kHz low quality), Whisper ka silence me "hallucinate" karke kuch text likh dena (known issue; VAD se silence hatao).

### 💻 Code karo

**Part 1: Whisper STT** (local; pehle `ffmpeg` install karo, ek `question.mp3` record karo)

```python
# ⚠️ API badal sakti hai, faster-whisper ke GitHub README se verify karein
from faster_whisper import WhisperModel

model = WhisperModel("small", device="cpu", compute_type="int8")
segments, info = model.transcribe("question.mp3", beam_size=5)
print("Language:", info.language, f"({info.language_probability:.2f})")
text = " ".join(seg.text.strip() for seg in segments)   # segments generator hai, ek hi baar loop hota hai
print("Text:", text)
```

Original `openai-whisper` version:

```python
import whisper

model = whisper.load_model("base")
result = model.transcribe("question.mp3")
print(result["text"])
```

**Part 2: Streaming LLM → sentence chunks → TTS (stdlib, chalao)**

```python
import re

def sentences_from_stream(text_chunks):
    """LLM ke tukdon (chunks) ko jodo, aur jaise hi poora sentence bane, yield karo."""
    buffer = ""
    for chunk in text_chunks:
        buffer += chunk
        # sentence end: . ? ! ya Hindi purn viram । ke baad space
        while (m := re.search(r"[.?!।]\s", buffer)):
            end = m.end()
            yield buffer[:end].strip()
            buffer = buffer[end:]
    if buffer.strip():
        yield buffer.strip()

# Fake LLM stream (asli me ye stream.text_stream se aayega)
fake_stream = ["Namaste! Aapka ", "order kal ", "deliver hoga. Kya ", "main aur kuch ", "madad karun?"]
for i, sent in enumerate(sentences_from_stream(fake_stream), 1):
    print(f"TTS ko bhejo #{i}: {sent}")
```

**Output:**
```
TTS ko bhejo #1: Namaste!
TTS ko bhejo #2: Aapka order kal deliver hoga.
TTS ko bhejo #3: Kya main aur kuch madad karun?
```

Asli Claude stream ke saath:

```python
with client.messages.stream(
    model=MODEL,
    max_tokens=16000,
    system="Tum voice assistant ho. Chhote sentences, koi markdown ya emoji nahi.",
    messages=[{"role": "user", "content": text}],      # STT ka output
) as stream:
    for sentence in sentences_from_stream(stream.text_stream):
        speak(sentence)    # tumhara TTS function (jaise pyttsx3 ya cloud TTS)
    final = stream.get_final_message()
print("Stop reason:", final.stop_reason)
```

**Part 3: Latency budget simulator (stdlib, chalao)**

```python
# ⏱️ Voice bot latency budget: user ke chup hone se bot ki pehli awaaz tak (milliseconds)
# Numbers example hain; apne system me measure karo!
budget_ms = 1500

sequential = {
    "VAD (user chup hua detect)": 300,
    "STT (poora audio -> text)": 700,
    "LLM (poora jawab)": 2500,
    "TTS (poora audio)": 800,
    "Network round trips": 200,
}
streaming = {
    "VAD (user chup hua detect)": 300,
    "STT (streaming, final text)": 250,
    "LLM (first sentence ready)": 600,
    "TTS (first audio chunk)": 200,
    "Network round trips": 150,
}

def report(name, stages):
    total = sum(stages.values())
    print(f"\n{name}")
    for stage, ms in stages.items():
        bar = "█" * (ms // 100)
        print(f"  {stage:<30}{ms:>5} ms {bar}")
    status = "✅ budget me" if total <= budget_ms else "❌ budget se bahar"
    print(f"  {'TOTAL':<30}{total:>5} ms  {status} (budget {budget_ms} ms)")

report("1) Sab kuch ek ke baad ek (no streaming)", sequential)
report("2) Streaming pipeline", streaming)
```

**Output:**
```

1) Sab kuch ek ke baad ek (no streaming)
  VAD (user chup hua detect)      300 ms ███
  STT (poora audio -> text)       700 ms ███████
  LLM (poora jawab)              2500 ms █████████████████████████
  TTS (poora audio)               800 ms ████████
  Network round trips             200 ms ██
  TOTAL                          4500 ms  ❌ budget se bahar (budget 1500 ms)

2) Streaming pipeline
  VAD (user chup hua detect)      300 ms ███
  STT (streaming, final text)     250 ms ██
  LLM (first sentence ready)      600 ms ██████
  TTS (first audio chunk)         200 ms ██
  Network round trips             150 ms █
  TOTAL                          1500 ms  ✅ budget me (budget 1500 ms)
```

Same components, **3 guna tez feel**. Ye sirf streaming aur "pehla sentence pehle" ka kamaal hai. ⚡ (Claude pe reasoning depth `output_config={"effort": "low"}` se kam karke bhi first token jaldi aa sakta hai; voice ke liye try karo.)

### 🧪 Khud karo (Mission)

- [ ] Apni awaaz me 3 sawal record karo (Hindi, English, Hinglish) aur `faster-whisper` `tiny` vs `small` ka text + time compare karo.
- [ ] `pyttsx3` (`pip install pyttsx3`) se `speak()` banao: `engine = pyttsx3.init(); engine.say(text); engine.runAndWait()`.
- [ ] Mini voice bot jodo: record → STT → Claude stream → sentence chunks → TTS. Har stage ka time `time.perf_counter()` se log karo.
- [ ] 🌶️ Latency simulator me "LLM first sentence" ko 600 se 1200 ms karo. Budget me rehne ke liye kaunse 2 stages optimize karoge?

> 💡 **Pro tip:** Voice bots me log "time to first audio" (user chup hone se bot ki pehli awaaz) ko main KPI rakhte hain. Ise dashboard pe P50 aur P95 dono dekho.

✅ **Day 3 done?** → `python tracker/progress.py log L3-CH10 3 "Whisper STT, TTS, voice pipeline latency"` 🔥

---

## ⚖️ Responsible AI corner

- **Images me PII:** Aadhaar/PAN card, face, number plates, medical reports. Sirf zaroori data bhejo, logs me raw image mat rakho, retention policy rakho (DPDP Act 2023 / GDPR, L3-CH13).
- **Voice = biometric jaisa sensitive:** recording se pehle user ko batao/consent lo ("Ye call record ho rahi hai").
- **Accent bias:** STT ki accuracy alag accents/languages/dialects pe alag hoti hai. Rural Bihar ka user aur Bengaluru ka user, dono pe test karo, warna ek group ko worse service milegi.
- **Voice cloning misuse:** TTS se kisi ki awaaz copy karna bina permission ke galat aur kai jagah illegal hai. Deepfake fraud calls badh rahe hain.
- **Over-trust:** invoice ka amount galat extract hua aur auto-pay ho gaya? Money wale flows me human approval/validation rules zaroori.

---

## 📝 Complete Revision Notes

**Core definitions:**
- **Modality:** data ka type (text, image, audio, video). **Multimodal** = multiple types samajhna.
- **VLM:** image + text input, text output. Image → patches → vision encoder (ViT) → projector → LLM tokens.
- **Image tokens:** image bhi context aur cost khaati hai; rough `≈ (w × h) / 750` (verify karein).
- **OCR:** image ke characters → text. Samajhta nahi, sirf padhta.
- **Structured extraction:** image → validated JSON (Pydantic + `messages.parse`).
- **Human-in-the-loop:** validation fail → insaan review kare.
- **STT/ASR:** awaaz → text (Whisper, faster-whisper, cloud STT).
- **TTS:** text → awaaz (pyttsx3, Piper/Coqui, cloud TTS).
- **VAD:** user ne bolna kab band kiya, detect karna.
- **Latency budget:** total allowed delay ko har stage me baantna.
- **Barge-in:** user beech me bole to bot ruk jaaye.

**Claude image block syntax:**
```python
{"type": "image", "source": {"type": "base64", "media_type": "image/png", "data": b64_string}}
{"type": "image", "source": {"type": "url", "url": "https://..."}}
# content = [image_block, {"type": "text", "text": "sawal"}]   -> image pehle, text baad me
```

**Structured output:**
```python
resp = client.messages.parse(model=MODEL, max_tokens=16000, messages=[...], output_format=MyPydanticModel)
obj = resp.parsed_output
```

**Whisper:**
```python
WhisperModel("small", device="cpu", compute_type="int8").transcribe("a.mp3")  # faster-whisper -> (segments, info)
whisper.load_model("base").transcribe("a.mp3")["text"]                      # openai-whisper
```

**Cheat-sheet:**

| Situation | Kya use karein |
|---|---|
| Lakhs clean printed forms, sirf text | OCR (sasta, tez) |
| Messy invoice, layout reasoning | VLM + structured output + validation |
| Chart/dashboard ka insight | VLM |
| PDF with citations | Claude `document` block |
| Offline/private STT | faster-whisper (local) |
| Voice bot fast feel | Streaming STT + LLM stream + sentence-wise TTS |
| Money/KYC flows | Validation rules + human review |

**⚠️ Common galtiyan:**
- File extension dekh ke `media_type` dena (magic bytes check karo)
- Bahut badi image bhejna → slow + mehenga; pehle resize
- Extracted JSON ko bina validation ke database/payment me daalna
- Image ke andar likhe text ko instruction maan lena (prompt injection)
- Voice bot me poore LLM jawab ka wait karke TTS chalana
- Voice output me markdown/emoji (TTS "asterisk asterisk" bolega 😅)
- Sirf ek accent pe STT test karna
- `faster-whisper` ke `segments` generator ko do baar loop karna (dusri baar khaali milega)

**🔑 Yaad rakhne wali 5 baatein:**
1. VLM = image patches ko tokens bana ke LLM me daalna; images tokens khaati hain.
2. OCR padhta hai, VLM samajhta hai; production me aksar hybrid + validation.
3. Structured output (Pydantic) + business rules = reliable extraction.
4. Voice bot = VAD → STT → LLM → TTS; latency budget har stage ka.
5. Streaming + "pehla sentence pehle" voice UX ka sabse bada lever hai.

---

## 🧠 Quiz Time

**Q1.** OCR aur VLM me ek main fark batao.
<details><summary>Answer dekho 👀</summary>

OCR sirf characters ko text me badalta hai; VLM text ke saath layout aur meaning bhi samajhta hai (jaise kaunsa number total hai, chart ka trend).
</details>

**Q2.** 900 × 750 pixel image ke approx kitne tokens (formula `w×h/750`)?
<details><summary>Answer dekho 👀</summary>

`900 × 750 / 750 = 900` tokens (approx).
</details>

**Q3.** 🐛 Bug dhundho: user ne `photo.png` upload kiya, code ne `media_type="image/png"` bheja, API ne error diya. Sabse likely wajah?
<details><summary>Answer dekho 👀</summary>

File asal me JPEG (ya kuch aur) thi, sirf naam `.png` tha. Magic bytes se type detect karo, extension se nahi.
</details>

**Q4.** Voice bot me LLM ka poora jawab aane ka wait karke TTS chalane me kya problem hai?
<details><summary>Answer dekho 👀</summary>

Time-to-first-audio bahut badh jaata hai (LLM ka poora time + TTS ka poora time). Stream karke pehla sentence bante hi TTS ko bhejo.
</details>

**Q5.** Invoice extraction me model ne total ₹2,000 diya jabki items ka sum ₹200 hai. System ko kya karna chahiye?
<details><summary>Answer dekho 👀</summary>

Validation rule fail → auto-approve nahi; retry ya human review queue me bhejo. Kabhi bhi unvalidated amount pe payment mat karo.
</details>

**Q6.** `faster-whisper` me `WhisperModel("small", device="cpu", compute_type="int8")` me `int8` kya karta hai?
<details><summary>Answer dekho 👀</summary>

Model weights 8-bit integers me quantize karta hai → CPU pe kam memory aur zyada speed, thodi si accuracy ki keemat pe (L3-CH08 quantization yaad karo).
</details>

**Q7.** Voice assistant ke system prompt me "koi markdown nahi" kyun likhte hain?
<details><summary>Answer dekho 👀</summary>

TTS markdown symbols ko bhi bol sakta hai ya ajeeb pauses deta hai. Voice ke liye plain, chhote sentences chahiye.
</details>

---

## 👾 Boss Fight: "Bill Buddy" — Photo se Expense Sheet + Voice Query

**Mission:** Ek CLI/FastAPI app banao jo bills ki photos ko validated JSON me badle, CSV me jode, aur voice se "is mahine food pe kitna kharch hua?" jaisa sawal sun ke jawab de.

**Steps:**
1. `projects/ch10-bill-buddy/` banao. `bills/` folder me 10+ bill photos rakho (apne ya sample; PII blur karo).
2. `extract.py`: har image → `image_block()` → `messages.parse(output_format=Invoice)` → `validate_invoice()` → pass ho to `expenses.csv`, fail ho to `review_queue.csv`.
3. `categorize`: vendor ke naam se category (food/travel/shopping) — simple rules ya LLM.
4. `voice.py`: question record/audio file → faster-whisper → CSV ka summary + sawal Claude ko → stream → sentence-wise TTS.
5. Har stage ka latency log (`latency.log`) aur README me P50 latency table.

**Done ki pehchaan (acceptance criteria):**
- [ ] 10 bills me se kam se kam 8 sahi extract (manual check table README me)
- [ ] Validation fail wale bills `review_queue.csv` me jaate hain, `expenses.csv` me nahi
- [ ] Voice sawal ka jawab audio me milta hai, time-to-first-audio log hota hai
- [ ] API key code me hardcoded nahi; raw images git me commit nahi (`.gitignore`)

**🌶️ Bonus:** Ek bar chart ka screenshot (monthly expense) bana ke Claude ko wapas bhejo aur pucho "3 saving tips do" — vision ka round trip! 🔁

> Project ko `projects/ch10-bill-buddy/` me rakho, README likho, commit + push karo.

> 🌟 **Signature Project unlock:** Bill Buddy **💸 Paisa Buddy (#8) ka v2** hai! Aur ye speech skills **🤖 JARVIS (#1) v2** (voice), **🎤 AI Interview Coach (#6) v2** aur **📚 Padhai Buddy (#7) v2** unlock karti hain. [Signature Projects](../projects/SIGNATURE_PROJECTS.md)

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| VLM andar se image kaise process karta hai? | Image → patches → vision encoder (ViT) embeddings → projector → LLM token space; LLM text + image tokens pe attention lagata hai. |
| OCR kab, VLM kab? | High-volume clean text + low cost → OCR. Messy layouts, charts, reasoning → VLM. Production me hybrid + validation. |
| Extraction me hallucination kaise kam karoge? | "Na dikhe to null" instruction, structured outputs, business-rule validation, confidence/human review, OCR cross-check. |
| Voice bot ki latency kaise kam karoge? | Streaming STT, LLM streaming + sentence-wise TTS, chhota/fast model ya kam effort, region close servers, VAD tuning, filler phrases. |
| Images ki cost kaise control karoge? | Resize/crop to relevant area, compress, sirf zaroori pages, OCR pre-filter, caching repeated prompts. |
| STT me Hinglish/accents ki problem? | Language-specific eval set banao (accents, noise), bada model ya fine-tuned STT, custom vocabulary/post-correction, word error rate (WER) track karo. |

**🏛️ System design: "Ek insurance company ko roz 50,000 claim documents (photos + PDFs) process karne hain. Design karo."**

Walkthrough:
1. **Ingestion:** upload → object storage (S3/Blob) → queue (har document ek job). Raw files encrypted, retention policy.
2. **Pre-processing:** type detect, de-skew/resize, PDF → pages. Duplicate detection (hash).
3. **Extraction:** cheap path pehle (OCR + rules); confidence kam ya complex layout → VLM with structured output. Batch API (async, sasta) jahan real-time zaroori nahi.
4. **Validation:** policy number format, amounts sum, dates, fraud signals. Fail → human review UI.
5. **Storage + audit:** extracted JSON + model version + prompt version + reviewer decision (audit trail for compliance).
6. **Eval + monitoring:** golden set of 500 labelled documents, field-level accuracy weekly, drift alerts, cost per document dashboard.
7. **Scale math:** 50,000/day ≈ 35/min average; peak 5× → workers autoscale on queue depth.

---

## 🌍 Real Duniya me

- **Accounts payable automation (GCCs of banks/FMCG):** invoices → extraction → 3-way match (PO, receipt, invoice) → ERP. Human sirf exceptions dekhte hain.
- **Customer support:** user screenshot bhejta hai ("ye error aa raha hai"), VLM error padh ke knowledge base se fix suggest karta hai.
- **Call centres / voice bots:** Hindi + English IVR replacement, call transcription + summary + sentiment for QA teams.
- **Architecture (voice bot):**
  ```
  Phone/WebRTC → VAD → streaming STT → Orchestrator (Claude + tools: order lookup, RAG)
             → sentence chunker → streaming TTS → caller
             ↘ transcripts + latency + cost logs → dashboard
  ```

---

## 📚 Free Resources

- **Claude docs: Vision** (platform.claude.com docs me "Vision" search karein)
- **OpenAI Whisper GitHub:** https://github.com/openai/whisper
- **faster-whisper GitHub:** https://github.com/SYSTRAN/faster-whisper
- **ViT paper:** "An Image is Worth 16x16 Words" (Dosovitskiy et al., 2020) — https://arxiv.org/abs/2010.11929
- **Whisper paper:** "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022) — https://arxiv.org/abs/2212.04356
- **Hugging Face Audio Course:** https://huggingface.co/learn (Audio course)
- **Tesseract OCR:** https://github.com/tesseract-ocr/tesseract

---

## ✅ Chapter Checklist

- [ ] VLM ka andar ka flow (patches → encoder → projector → LLM) samjha
- [ ] Claude ko base64 aur URL image bheji
- [ ] Image tokens/cost ka andaaza laga sakta hoon
- [ ] OCR vs VLM ka trade-off bata sakta hoon
- [ ] Pydantic + `messages.parse` se invoice extraction + validation
- [ ] Whisper/faster-whisper se transcription
- [ ] STT → LLM → TTS pipeline aur latency budget
- [ ] Boss Fight "Bill Buddy" GitHub pe push

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════════╗
   🎉  👁️ MULTIMODAL MAVEN  UNLOCKED!  🎉
   +160 XP  ·  Chapter L3-CH10 complete
╚══════════════════════════════════════════╝
```

```bash
python tracker/progress.py done L3-CH10
git add . && git commit -m "Complete L3-CH10: Multimodal vision aur speech" && git push
```

## ⏭️ Agle Chapter me...

Tumhara AI ab padhta, dekhta, sunta aur bolta hai. 😎 Lekin ek sawal: **tumhe kaise pata ki wo sahi bol raha hai?** "Mujhe achha laga" engineering nahi hai. Agle chapter me hum AI ke liye **unit tests** banayenge: golden datasets, RAGAS metrics, aur ek **AI judge** jo doosre AI ki copy check karega! 📏⚖️

👉 [L3-CH11: Evaluation: RAGAS LLM-as-Judge Golden Datasets](ch11-evaluation-ragas-llm-judge.md)
