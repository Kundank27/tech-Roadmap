# 🌐 L1-CH11: Internet kaise baat karta hai: HTTP, REST aur FastAPI

> ⏱️ **Time:** 5 din (2 ghante/din) · 🏅 **Badge:** 🌐 API Explorer · ⭐ **XP:** 5 × 20 + 100 = 200
> 🎯 **Is chapter ke baad tum kar paoge:** Kisi bhi REST API ko Python `requests` se call karna (timeouts, retries, errors ke saath), aur **FastAPI** se apni khud ki CRUD API banana, test karna aur `/docs` pe dikhana.
> 📌 **Pehle ye aana chahiye:** [L1-CH05: Strings Files JSON aur Errors](ch05-strings-files-json-errors.md) · [L1-CH07: Pro Python Setup](ch07-pro-python-setup.md) · [L1-CH10: SQL Basics](ch10-sql-basics.md)

---

## 🎬 Kahani: Restaurant ka waiter 🍽️

Tum restaurant me baithe ho. Tum seedha kitchen me ghus ke chef ko nahi bolte "ek paneer tikka banao". Tum **waiter** ko bolte ho. Waiter order **likh ke** kitchen le jaata hai, kitchen khana banata hai, waiter plate wapas laata hai. Agar paneer khatam hai to waiter aake bolta hai "sorry sir, aaj nahi hai".

- Tum = **client** (tumhara phone, browser, Python script)
- Kitchen = **server** (Swiggy ka computer, jisme database aur logic hai)
- Waiter = **API** (Application Programming Interface)
- Order slip ka fixed format = **HTTP** protocol
- "Sorry, khatam hai" = **status code** (404!)

Jab tum Swiggy pe "Biryani near me" search karte ho, phone ek HTTP request bhejta hai, server JSON me restaurants ki list lautata hai, app use sundar cards me dikhati hai. Aur jab tum Level 2 me Claude ya kisi bhi LLM ko call karoge? Wo bhi bas **ek HTTP POST request** hai! 🤖

Is chapter me hum pehle "customer" banenge (APIs call karenge), phir khud "restaurant" kholenge (apni API banayenge). 🍛

---

## 📅 Day 1: Client-Server, URL aur HTTP Methods

### 📖 Samjho

**Client-server model:** Client request bhejta hai, server response deta hai. Server hamesha "on" rehta hai aur hazaron clients ko serve karta hai. Ek request ka cycle:

1. Tum `https://api.github.com/users/octocat` likhte ho.
2. **DNS** (internet ki phonebook) batata hai `api.github.com` ka IP address kya hai.
3. Client us IP se connection banata hai (HTTPS me upar se encryption: **TLS**, jisse beech me koi padh na sake 🔒).
4. Client **HTTP request** bhejta hai, server **HTTP response** lautata hai.

**URL ki anatomy** (pata jaisa: shehar, mohalla, ghar number):

```
https://www.swiggy.com:443/search/restaurants?city=pune&veg=true#top
└─┬─┘   └──────┬──────┘└┬┘└────────┬────────┘└────────┬────────┘└┬┘
scheme       host     port       path          query string   fragment
```

| Hissa | Matlab | Analogy |
|---|---|---|
| scheme | `http` ya `https` (secure) | Courier ka type |
| host | Server ka naam (domain) | Shehar + building |
| port | Server pe kaunsa "darwaza" (https default 443, http 80) | Flat number |
| path | Server pe kaunsa resource | Kaunsa department |
| query string | `?key=value&key2=value2`, extra filters | "Sirf veg dikhao" |
| fragment | `#top`, page ke andar jagah; **server tak jaata hi nahi** | Kitaab me bookmark |

**HTTP request** ke 4 hisse: **method** (kya karna hai), **URL**, **headers** (extra info), **body** (data, optional). Raw request aisi dikhti hai (ye plain text hi hai!):

```
POST /notes HTTP/1.1
Host: api.example.com
Content-Type: application/json
Authorization: Bearer abc123

{"title": "Chai peeni hai"}
```

**HTTP methods** (verbs, yaani "kya karna hai"):

| Method | Kaam | CRUD | Restaurant analogy |
|---|---|---|---|
| `GET` | Data padhna | Read | "Menu dikhao" |
| `POST` | Naya resource banana | Create | "Naya order lo" |
| `PUT` | Poora resource replace | Update (full) | "Mera poora order badal do" |
| `PATCH` | Thoda sa update | Update (partial) | "Sirf mirch kam kar do" |
| `DELETE` | Hatana | Delete | "Order cancel karo" |

`GET` me body nahi bhejte; data URL (query params) me jaata hai. `POST/PUT/PATCH` me data body me (aksar JSON).

### 💻 Code karo

Python ke standard library se URL ka postmortem karo, `projects/ch11/url_parts.py`:

```python
from urllib.parse import urlparse, parse_qs

url = "https://www.swiggy.com:443/search/restaurants?city=pune&veg=true#top"
u = urlparse(url)
print("scheme  :", u.scheme)
print("host    :", u.hostname)
print("port    :", u.port)
print("path    :", u.path)
print("query   :", u.query)
print("params  :", parse_qs(u.query))
print("fragment:", u.fragment)
```

**Output:**
```
scheme  : https
host    : www.swiggy.com
port    : 443
path    : /search/restaurants
query   : city=pune&veg=true
params  : {'city': ['pune'], 'veg': ['true']}
fragment: top
```

Ab terminal se pehli **real API call** (`curl` Windows 10+, Mac, Linux sab me aata hai):

```bash
curl -i https://api.github.com/users/octocat
```

`-i` se response ke **headers** bhi dikhenge: `HTTP/2 200`, `content-type: application/json; charset=utf-8`, `x-ratelimit-limit: 60`... aur neeche JSON body jisme `"login": "octocat"`, `"public_repos"` etc. Ye wahi data hai jo GitHub ki website pe profile page dikhata hai, bas bina design ke. 😎

> 💡 Browser me F12 dabao → **Network** tab → koi bhi website reload karo. Har line ek HTTP request hai! Kisi pe click karke Headers, Response dekho. Ek normal website 50-200 requests karti hai.

### 🧪 Khud karo (Mission)

- [ ] `urlparse` se `https://www.irctc.co.in/nget/train-search?from=NDLS&to=BCT` todo. Port kya aaya aur kyun (`None`)?
- [ ] Browser DevTools Network tab me kisi site ki 3 requests ke method aur status code note karo
- [ ] `curl -i https://api.github.com/users/<tumhara-github-username>` chalao, apne `public_repos` dekho
- [ ] 🌶️ `curl -X POST https://api.github.com/users/octocat -i` chalao. Kaunsa status aaya? Socho kyun (hint: is URL pe POST allowed nahi)

> 💡 **Fun fact:** HTTP 1991 me Tim Berners-Lee ne banaya tha, CERN me. Pehle version me sirf ek method tha: `GET`. 😄

✅ **Day 1 done?** → `python tracker/progress.py log L1-CH11 1 "client-server, URL, HTTP methods"` 🔥

---

## 📅 Day 2: Status Codes, Headers, JSON aur REST

### 📖 Samjho

**Status codes** = server ka "mood report" 3-digit number me. Pehla digit category batata hai:

| Range | Matlab | Common codes |
|---|---|---|
| **2xx** ✅ | Sab theek | `200 OK`, `201 Created` (POST se bana), `204 No Content` (delete ho gaya, kuch lautane ko nahi) |
| **3xx** ↪️ | Kahin aur jao | `301 Moved Permanently`, `304 Not Modified` (cache wala use karo) |
| **4xx** 🙋 | **Client ki galti** | `400 Bad Request`, `401 Unauthorized` (tum kaun? login/key missing), `403 Forbidden` (pata hai kaun ho, permission nahi), `404 Not Found`, `405 Method Not Allowed`, `422 Unprocessable` (data format galat), `429 Too Many Requests` (dheere bhai!) |
| **5xx** 🔥 | **Server ki galti** | `500 Internal Server Error`, `502 Bad Gateway`, `503 Service Unavailable`, `504 Gateway Timeout` |

Yaad rakhne ki trick: **4xx = "tum"**, **5xx = "hum"**. 4xx pe request same bhejoge to same error aayega (fix karo). 5xx aur 429 pe thoda ruk ke **retry** karna sense banata hai.

**Headers** = request/response ke saath extra info, `Key: Value` format me. Jaise parcel ke upar likhi details.
- `Content-Type: application/json` = body me JSON hai
- `Accept: application/json` = mujhe JSON me jawab chahiye
- `Authorization: Bearer <token>` = meri pehchaan (API key/token)
- `User-Agent` = client kaun hai (browser/script)
- `Retry-After: 30` = 30 second baad aana (429/503 ke saath)

**JSON** (JavaScript Object Notation) = APIs ki common bhasha. Python dict jaisa dikhta hai, lekin **text** hai. Fark yaad rakho: JSON me `true/false/null` (chhote), Python me `True/False/None`; JSON me strings hamesha **double quotes**. `json.dumps()` dict → text, `json.loads()` text → dict (Chapter 5 yaad hai?).

```python
import json
order = {"item": "Masala Dosa", "qty": 2, "price": 90.5, "is_veg": True, "addons": ["chutney"], "coupon": None}
text = json.dumps(order)
print(text)
# {"item": "Masala Dosa", "qty": 2, "price": 90.5, "is_veg": true, "addons": ["chutney"], "coupon": null}
```

**REST** (REpresentational State Transfer) = API design karne ka popular style. Main principles:
1. **Resources** nouns hain, URLs me: `/users`, `/users/42`, `/users/42/orders`. Verbs URL me nahi (`/getUser` ❌), verb = HTTP method.
2. **Methods** se action: `GET /notes` (list), `POST /notes` (create), `GET /notes/5`, `PUT /notes/5`, `DELETE /notes/5`.
3. **Stateless:** har request apne aap me complete (auth token, saari info saath). Server pichli request "yaad" nahi rakhta. (Ye baat LLM APIs me bahut important hogi: chatbot ko memory tumhe khud bhejni padti hai! Chapter 17 me dekhoge.)
4. **Sahi status codes** lautao (error pe bhi 200 lautana = bura design).
5. Representation aksar JSON.

**Query params vs path params vs body:**

| Kahan | Kab use karein | Example |
|---|---|---|
| Path param | Specific resource ki pehchaan | `/users/octocat`, `/notes/5` |
| Query param | Filter, sort, pagination (optional cheezein) | `/repos?sort=updated&per_page=3` |
| Body (JSON) | Create/update ka data, bada ya sensitive data | `POST /notes` with `{"title": "..."}` |

Passwords/keys kabhi query string me nahi (URLs logs aur browser history me save hote hain); headers ya body me.

**Idempotency** (bada word, simple idea): same request **1 baar ya 10 baar** bhejo, server ki final state same rahe.
- `GET`, `PUT`, `DELETE` idempotent hain. "Note 5 delete karo" 10 baar bolo, note ek hi baar delete hua.
- `POST` idempotent **nahi**. "Naya order banao" 3 baar bheja = 3 orders! 😱 (UPI payment double na kate, isliye payment APIs **idempotency key** header use karti hain.)
- Ye isliye important hai kyunki network fail hone pe **retry** karte ho. Idempotent request retry karna safe; POST retry karne se pehle socho.

### 💻 Code karo

`pip install requests` (venv me!), phir `projects/ch11/github_user.py`:

```python
import requests

url = "https://api.github.com/users/octocat"
resp = requests.get(url, headers={"Accept": "application/vnd.github+json"}, timeout=10)

print("Status      :", resp.status_code)
print("Content-Type:", resp.headers.get("Content-Type"))
print("Rate limit  :", resp.headers.get("X-RateLimit-Remaining"), "/", resp.headers.get("X-RateLimit-Limit"))

data = resp.json()            # JSON text -> Python dict
print("Name        :", data["name"])
print("Public repos:", data["public_repos"])
print("Followers   :", data["followers"])
```

**Output (Dec 2026 me aisa aaya; numbers live hain, badalte rahenge):**
```
Status      : 200
Content-Type: application/json; charset=utf-8
Rate limit  : 57 / 60
Name        : The Octocat
Public repos: 8
Followers   : 25608
```

Query params ko `params=` se bhejo (requests khud URL banata hai aur special characters encode karta hai):

```python
import requests

resp = requests.get("https://api.github.com/users/octocat/repos",
                    params={"sort": "updated", "per_page": 3}, timeout=10)
print(resp.url)
for repo in resp.json():
    print(f"- {repo['name']} ⭐ {repo['stargazers_count']}")

r = requests.get("https://api.github.com/users/this-user-should-not-exist-xyz-123", timeout=10)
print(r.status_code, r.json().get("message"))
```

**Output (example):**
```
https://api.github.com/users/octocat/repos?sort=updated&per_page=3
- Hello-World ⭐ 4085
- Spoon-Knife ⭐ 14343
- octocat.github.io ⭐ 1227
404 Not Found
```

Dhyan do: 404 pe `requests` **exception nahi** phenkta. Status khud check karna padta hai (ya `resp.raise_for_status()`, kal dekhenge).

### 🧪 Khud karo (Mission)

- [ ] Apne GitHub username ke liye name, public_repos, created_at print karo
- [ ] `https://api.github.com/repos/python/cpython` se stars (`stargazers_count`) aur `language` nikalo
- [ ] Ek table banao: tumhare 5 favourite apps ke 2-2 actions ke liye method + URL design karo (jaise Zomato: `POST /orders`, `GET /restaurants?city=pune`)
- [ ] 🌶️ `DELETE /cart/items/7` aur `POST /payments` me se kaunsa retry karna safe hai? Ek paragraph me apne shabdon me likho (idempotency)

> 💡 **Pro tip:** GitHub bina login ke ek IP se sirf **60 requests/hour** deta hai (`X-RateLimit-Limit` dekha?). Token lagane se limit badhti hai. Har API ki rate limit hoti hai, LLM APIs ki bhi. Docs me "rate limits" section hamesha padho.

✅ **Day 2 done?** → `python tracker/progress.py log L1-CH11 2 "status codes, headers, JSON, REST, idempotency"` 🔥

---

## 📅 Day 3: Production jaisi API calls: Timeouts, Retries, 429, API Keys

### 📖 Samjho

Tutorial me API hamesha chalti hai. Real duniya me: network slow, server down, rate limit, key expire. Ek **professional** API client ye 5 cheezein karta hai:

**1. Timeout hamesha lagao.** `requests` ka default timeout **koi nahi** hai, matlab server ne jawab na diya to tumhara program hamesha ke liye latak sakta hai. 🥶 `timeout=10` (seconds) ya `timeout=(3, 10)` (connect, read).

**2. Status check karo.** `resp.raise_for_status()` 4xx/5xx pe `requests.HTTPError` phenkta hai. `resp.ok` = status < 400.

**3. Sahi errors pakdo:**
- `requests.Timeout` = server ne time pe jawab nahi diya
- `requests.ConnectionError` = pahunch hi nahi paaye (internet off, DNS fail)
- `requests.HTTPError` = `raise_for_status()` se aaya
- Sabka parent: `requests.RequestException`

**4. Retry sirf sahi cases me, backoff ke saath.**
- Retry karo: `429`, `5xx`, timeout, connection error (aur sirf idempotent requests, ya jinke saath idempotency key ho).
- Retry mat karo: `400`, `401`, `403`, `404`, `422` (same galti dobara hogi).
- **Exponential backoff:** 1s, 2s, 4s, 8s... har baar double wait. Kyun? Agar server overloaded hai aur 1000 clients turant retry karein to server aur doob jayega. Thoda wait = sabka bhala. Production me thoda random "jitter" bhi jodte hain taaki sab ek saath na lautein.
- `429` ke saath `Retry-After` header aaye to wahi maano.

**5. API keys safe rakho.** API key = tumhara password + credit card. Leak hui to koi bhi tumhare naam pe bill bana dega. 💸
- Code me kabhi hardcode nahi. **Environment variable** se padho: `os.environ["MY_API_KEY"]` (na mile to clear error) ya `os.getenv("MY_API_KEY")`.
- Local dev me `.env` file + `python-dotenv`, aur `.env` ko **`.gitignore`** me (Chapter 7/8 yaad hai).
- Aksar header me jaati hai: `Authorization: Bearer <key>` ya API-specific header (jaise `x-api-key`). Docs dekho.
- Leak ho jaaye to **pehle revoke/rotate**, phir baaki kaam.

> 🤖 LLM SDKs (Anthropic, OpenAI) andar se yahi sab karte hain: timeout, 429/5xx pe automatic retries with backoff, typed errors. Chapter 17 me ye tumhe free me milega, lekin samajh ab aa rahi hai. 😉

### 💻 Code karo

Hum ek local "naraz server" banayenge jo pehli 2 requests pe `429` deta hai, phir apna retry function test karenge. Koi internet nahi chahiye! `projects/ch11/retry_demo.py`:

```python
# retry_demo.py - local "naraz server" jo pehle 2 baar 429 deta hai
import threading, time, json
from http.server import BaseHTTPRequestHandler, HTTPServer
import requests

calls = {"n": 0}

class MoodyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        calls["n"] += 1
        if calls["n"] <= 2:                       # pehle 2 request: "ruko bhai!"
            self.send_response(429)
            self.send_header("Retry-After", "1")
            self.end_headers()
            return
        body = json.dumps({"msg": "Ab aao, swagat hai!"}).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):                 # server ke logs chup
        pass

server = HTTPServer(("127.0.0.1", 8765), MoodyHandler)
threading.Thread(target=server.serve_forever, daemon=True).start()


def get_with_retry(url, max_retries=4, timeout=5):
    """429 / 5xx / network error pe exponential backoff ke saath retry."""
    for attempt in range(max_retries + 1):
        try:
            resp = requests.get(url, timeout=timeout)
        except (requests.ConnectionError, requests.Timeout) as e:
            if attempt == max_retries:
                raise
            wait = 2 ** attempt
            print(f"  network error ({type(e).__name__}), {wait}s baad retry...")
            time.sleep(wait)
            continue

        if resp.status_code == 429 or resp.status_code >= 500:
            if attempt == max_retries:
                resp.raise_for_status()
            # Server ne Retry-After bataya to wahi maano, warna 1, 2, 4, 8...
            wait = int(resp.headers.get("Retry-After", 2 ** attempt))
            print(f"  attempt {attempt + 1}: {resp.status_code}, {wait}s ruk ke retry...")
            time.sleep(wait)
            continue

        resp.raise_for_status()      # baaki 4xx (400, 401, 404) pe retry bekaar, seedha error
        return resp

resp = get_with_retry("http://127.0.0.1:8765/")
print("Final:", resp.status_code, resp.json())
print("Total calls:", calls["n"])
server.shutdown()
```

**Output:**
```
  attempt 1: 429, 1s ruk ke retry...
  attempt 2: 429, 1s ruk ke retry...
Final: 200 {'msg': 'Ab aao, swagat hai!'}
Total calls: 3
```

API key wala pattern (template, koi real key nahi chahiye abhi):

```python
import os
import requests

API_KEY = os.environ.get("WEATHER_API_KEY")       # .env / terminal se set karo
if not API_KEY:
    raise SystemExit("WEATHER_API_KEY set nahi hai. README dekho.")

try:
    resp = requests.get(
        "https://api.example.com/v1/weather",          # placeholder URL
        params={"city": "Pune"},
        headers={"Authorization": f"Bearer {API_KEY}"},
        timeout=(3, 10),
    )
    resp.raise_for_status()
    print(resp.json())
except requests.HTTPError as e:
    if e.response.status_code == 401:
        print("Key galat ya expire. Naya key banao.")
    else:
        print("HTTP error:", e.response.status_code)
except requests.RequestException as e:
    print("Network issue:", e)
```

### 🐛 Bug dhundho

```python
resp = requests.get("https://api.github.com/users/octocat")
print(resp.json()["name"])
```
Code chalta hai, phir bug kahan? **Timeout nahi hai!** Server atak gaya to script hamesha ke liye latak jayegi. Aur status check bhi nahi; 404/500 pe `resp.json()["name"]` `KeyError` ya JSON error dega. Fix: `timeout=10` + `resp.raise_for_status()`. ✅

### 🧪 Khud karo (Mission)

- [ ] Retry demo me `calls["n"] <= 2` ko `<= 10` karo. Kitni attempts ke baad kya exception aaya?
- [ ] `requests.get("https://api.github.com/users/octocat", timeout=0.001)` chalao aur `requests.Timeout` pakdo
- [ ] Apne retry function me **jitter** jodo: `wait + random.uniform(0, 0.5)`
- [ ] 🌶️ GitHub ka **personal access token** banao (fine-grained, read-only), `.env` me rakho, `python-dotenv` se load karke `Authorization: Bearer` header bhejo, aur `X-RateLimit-Limit` me fark dekho. `.env` ko `.gitignore` me daalna mat bhoolna!

> 💡 **Pro tip:** Production code me retries ke liye log aksar libraries use karte hain (jaise `urllib3` ka `Retry` with `requests` `HTTPAdapter`, ya `tenacity`). Lekin interview me "retry with exponential backoff khud likho" bhi poocha jaata hai, isliye logic samajhna zaroori.

✅ **Day 3 done?** → `python tracker/progress.py log L1-CH11 3 "timeouts, retries, 429, API keys"` 🔥

---

## 📅 Day 4: FastAPI: apna restaurant kholo 🍳

### 📖 Samjho

Ab tak hum **customer** the. Ab hum **kitchen** banayenge, yaani apni API.

**FastAPI** = Python ka modern web framework APIs banane ke liye. Kyun popular hai (GenAI duniya me khas kar)?
- Bahut kam code. Type hints se hi validation ho jaata hai.
- **Automatic interactive docs** `/docs` pe (Swagger UI): browser se hi API try kar sakte ho.
- Fast, async support (LLM calls jaise slow I/O ke liye badhiya).
- Zyada tar LLM/RAG backends ke tutorials aur production services FastAPI me milenge. Alternatives: Flask (purana, simple), Django (bada, full website ke liye).

**Core concepts:**
- `app = FastAPI()` = tumhara restaurant.
- **Route / endpoint** = method + path, jaise `GET /menu`. Decorator `@app.get("/menu")` function ko us route se jodta hai (decorator = function pe "sticker" jo uska behaviour badhata hai).
- Function jo return kare (dict, list, Pydantic model), FastAPI use **JSON** bana ke bhejta hai.
- **Path param:** `@app.get("/menu/{item}")` + `def get_item(item: str)`.
- **Query param:** function ka argument jo path me nahi hai, wo query param ban jaata hai: `def get_menu(max_price: int | None = None)` → `/menu?max_price=20`. Default diya = optional.
- Type hint `int` likha aur user ne `abc` bheja? FastAPI khud **422** error deta hai, tumhe ek line likhni nahi padi. 🪄
- **Uvicorn** = ASGI server jo app ko actually chalata hai (restaurant ka building + darwaza).

**Pydantic** = data ka "security guard". Class banao jisme fields + types hon; galat data aaya to clear error. FastAPI request body ko Pydantic model se validate karta hai.

```python
from pydantic import BaseModel, Field, ValidationError

class Order(BaseModel):
    item: str
    qty: int = Field(gt=0, le=20)       # 1 se 20 ke beech
    is_veg: bool = True

o = Order(item="Paneer Roll", qty="3")  # "3" text tha, int ban gaya
print(o)                    # item='Paneer Roll' qty=3 is_veg=True
print(o.model_dump())       # {'item': 'Paneer Roll', 'qty': 3, 'is_veg': True}
print(o.model_dump_json())  # {"item":"Paneer Roll","qty":3,"is_veg":true}

try:
    Order(item="Biryani", qty=0)
except ValidationError as e:
    print(e.errors()[0]["msg"])   # Input should be greater than 0
```

(Ye Pydantic v2 syntax hai: `model_dump()`. Purane tutorials me `.dict()` dikhega, wo v1 tha.)

### 💻 Code karo

```bash
pip install fastapi uvicorn
```

`projects/ch11/tapri_api/main.py`:

```python
# main.py - pehli FastAPI app
from fastapi import FastAPI

app = FastAPI(title="Chai Tapri API ☕")

MENU = {"chai": 15, "samosa": 20, "vada-pav": 25}


@app.get("/")
def home():
    return {"message": "Sharma ji ki tapri me swagat hai!"}


@app.get("/menu")
def get_menu(max_price: int | None = None):          # query param (optional)
    if max_price is None:
        return MENU
    return {item: p for item, p in MENU.items() if p <= max_price}


@app.get("/menu/{item}")
def get_item(item: str):                              # path param
    if item not in MENU:
        return {"error": f"{item} menu me nahi hai"}  # 🐛 isme ek design bug hai, neeche dekho
    return {"item": item, "price": MENU[item]}
```

Chalao:

```bash
cd projects/ch11/tapri_api
uvicorn main:app --reload
```

`main:app` = "`main.py` file ke andar `app` object". `--reload` = code save karte hi server restart (sirf development ke liye). Ab browser me:

| URL | Response |
|---|---|
| `http://127.0.0.1:8000/` | `{"message": "Sharma ji ki tapri me swagat hai!"}` |
| `http://127.0.0.1:8000/menu?max_price=20` | `{"chai": 15, "samosa": 20}` |
| `http://127.0.0.1:8000/menu/samosa` | `{"item": "samosa", "price": 20}` |
| `http://127.0.0.1:8000/menu?max_price=abc` | **422** + `"Input should be a valid integer, unable to parse string as an integer"` |
| `http://127.0.0.1:8000/docs` | 🤩 Interactive Swagger UI, "Try it out" button ke saath |

Server band karna: terminal me `Ctrl + C`.

### 🐛 Bug dhundho

`/menu/pizza` pe response `{"error": "pizza menu me nahi hai"}` aata hai, status **200 OK**. Kya galat hai? REST rule tod diya: "nahi mila" ka status **404** hona chahiye. Client code `status == 200` dekh ke samjhega sab theek hai! Fix (kal poora dekhenge):

```python
from fastapi import HTTPException
...
    if item not in MENU:
        raise HTTPException(status_code=404, detail=f"{item} menu me nahi hai")
```

### 🧪 Khud karo (Mission)

- [ ] `/menu/pizza` wala bug `HTTPException` se fix karo aur `/docs` me 404 dekho
- [ ] Naya endpoint `GET /bill?chai=2&samosa=1` jo total amount lautaye
- [ ] `/docs` khol ke har endpoint "Try it out" se chalao. `/redoc` bhi kholo (doosra docs style)
- [ ] 🌶️ `Order` Pydantic model ke saath `POST /order` banao jo menu me na hone wale item pe 404 aur qty > 20 pe 422 de

> 💡 **Fun fact:** `/docs` page **OpenAPI** naam ke standard spec se banta hai (`/openapi.json` kholo!). Isi spec se doosre log tumhari API ka client code auto-generate kar sakte hain. Aur LLM "tool calling" me bhi functions ko JSON Schema se describe karte hain, same family ka idea. 🤖

✅ **Day 4 done?** → `python tracker/progress.py log L1-CH11 4 "FastAPI basics, path/query params, Pydantic"` 🔥

---

## 📅 Day 5: FastAPI CRUD + Testing

### 📖 Samjho

**CRUD** = Create, Read, Update, Delete. Lagbhag har backend yahi 4 kaam karta hai. REST mapping:

| Kaam | Method + Path | Success status | Fail |
|---|---|---|---|
| Create | `POST /notes` | `201 Created` + naya note | `422` galat data |
| List | `GET /notes?tag=x&limit=10` | `200` + list | |
| Read one | `GET /notes/{id}` | `200` + note | `404` |
| Update | `PUT /notes/{id}` | `200` + updated note | `404`, `422` |
| Delete | `DELETE /notes/{id}` | `204 No Content` | `404` |

**Input model vs Output model:** client `id` aur `created_at` nahi bhejta, server banata hai. Isliye 2 models: `NoteIn` (client se aane wala) aur `Note` (server se jaane wala, `id` ke saath). `response_model=Note` FastAPI ko batata hai ki response ka shape kya hoga (docs me bhi dikhega, aur extra fields filter ho jaate hain, jaise kabhi password hash galti se na chala jaaye).

**HTTPException** = "waiter ka sorry". `raise HTTPException(status_code=404, detail="...")` se function wahin rukta hai aur client ko sahi status jaata hai.

**Testing:** `fastapi.testclient.TestClient` (andar `httpx` use karta hai, `pip install httpx`) se bina server chalaye API test hoti hai. `pytest` (Chapter 7) ke saath milake har endpoint ka test likho. Professional teams me bina tests ke API merge nahi hoti.

⚠️ Abhi data ek Python **dict** me hai, server restart = data gayab. Boss Fight me isko Chapter 10 wale **SQLite** se jodoge!

### 💻 Code karo

`projects/ch11/notes_api/main.py`:

```python
# main.py - Notes CRUD API (in-memory)
from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(title="Notes API 📝")


class NoteIn(BaseModel):                     # client kya bhejega
    title: str = Field(min_length=1, max_length=100)
    body: str = ""
    tags: list[str] = []                     # Pydantic har object ke liye nayi list banata hai, safe hai


class Note(NoteIn):                          # server kya lautayega
    id: int
    created_at: datetime


notes: dict[int, Note] = {}                  # abhi "database" = dict (restart pe data gayab)
next_id = 1


@app.post("/notes", response_model=Note, status_code=status.HTTP_201_CREATED)
def create_note(note_in: NoteIn):
    global next_id
    note = Note(id=next_id, created_at=datetime.now(timezone.utc), **note_in.model_dump())
    notes[next_id] = note
    next_id += 1
    return note


@app.get("/notes", response_model=list[Note])
def list_notes(tag: str | None = None, limit: int = 10):
    result = list(notes.values())
    if tag:
        result = [n for n in result if tag in n.tags]
    return result[:limit]


@app.get("/notes/{note_id}", response_model=Note)
def get_note(note_id: int):
    if note_id not in notes:
        raise HTTPException(status_code=404, detail="Note nahi mila")
    return notes[note_id]


@app.put("/notes/{note_id}", response_model=Note)
def update_note(note_id: int, note_in: NoteIn):
    if note_id not in notes:
        raise HTTPException(status_code=404, detail="Note nahi mila")
    old = notes[note_id]
    notes[note_id] = Note(id=note_id, created_at=old.created_at, **note_in.model_dump())
    return notes[note_id]


@app.delete("/notes/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_note(note_id: int):
    if notes.pop(note_id, None) is None:
        raise HTTPException(status_code=404, detail="Note nahi mila")
```

`uvicorn main:app --reload` chala ke `/docs` se try karo. Ya `curl` se:

```bash
curl -X POST http://127.0.0.1:8000/notes -H "Content-Type: application/json" -d "{\"title\": \"Chai\", \"body\": \"Adrak wali\", \"tags\": [\"food\"]}"
```

**Responses (TestClient se check kiye):**
```
POST /notes {"title": "Chai", ...}  → 201 {'title': 'Chai', 'body': 'Adrak wali', 'tags': ['food'], 'id': 1, 'created_at': '2026-12-14T13:21:52.796964Z'}
POST /notes {"title": ""}           → 422 {'detail': [{'type': 'string_too_short', 'loc': ['body', 'title'], 'msg': 'String should have at least 1 character', ...}]}
GET  /notes?tag=food                → 200 (1 note)
GET  /notes/42                      → 404 {'detail': 'Note nahi mila'}
DELETE /notes/1                     → 204 (empty body)
```

Ab tests, `projects/ch11/notes_api/test_main.py`:

```python
# test_main.py - pytest se API test
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_create_and_get_note():
    r = client.post("/notes", json={"title": "DSA", "body": "Two Sum karo", "tags": ["study"]})
    assert r.status_code == 201
    note_id = r.json()["id"]

    r = client.get(f"/notes/{note_id}")
    assert r.status_code == 200
    assert r.json()["title"] == "DSA"


def test_validation_error():
    r = client.post("/notes", json={"title": ""})      # khaali title allowed nahi
    assert r.status_code == 422


def test_missing_note_404():
    assert client.get("/notes/9999").status_code == 404


def test_update_and_delete():
    note_id = client.post("/notes", json={"title": "Old"}).json()["id"]
    r = client.put(f"/notes/{note_id}", json={"title": "New", "tags": ["x"]})
    assert r.json()["title"] == "New"
    assert client.delete(f"/notes/{note_id}").status_code == 204
    assert client.get(f"/notes/{note_id}").status_code == 404
```

```bash
pip install httpx pytest
pytest -q
```

**Output:**
```
....                                                                     [100%]
4 passed in 1.01s
```

### 🧪 Khud karo (Mission)

- [ ] `PATCH /notes/{id}` banao jo sirf diye gaye fields update kare (hint: ek `NoteUpdate` model jisme sab fields optional `= None`, phir `model_dump(exclude_unset=True)`)
- [ ] `GET /notes?q=chai` search add karo (title ya body me word ho to)
- [ ] Har naye feature ka ek pytest test likho
- [ ] 🌶️ `limit` ko `Query(10, ge=1, le=100)` se validate karo (`from fastapi import Query`) aur test karo ki `limit=0` pe 422 aata hai

> 💡 **Pro tip:** Interview me "ek CRUD API bana ke dikhao" common hai. Sahi status codes (201, 204, 404, 422), input/output models alag, aur tests: ye 3 cheezein tumhe baaki freshers se alag dikhayengi. 💼

✅ **Day 5 done?** → `python tracker/progress.py log L1-CH11 5 "FastAPI CRUD aur TestClient tests"` 🔥

---

## 🧰 Tools & Technologies

| Tool | Kaam | Install |
|---|---|---|
| `curl` | Terminal se HTTP requests | OS me built-in |
| Browser DevTools (F12 → Network) | Requests/responses dekhna | Built-in |
| `requests` | Python HTTP client (sync) | `pip install requests` |
| `httpx` | Modern HTTP client (sync + async), TestClient ke liye bhi | `pip install httpx` |
| FastAPI | API framework | `pip install fastapi` |
| Uvicorn | ASGI server jo FastAPI app chalata hai | `pip install uvicorn` |
| Pydantic | Data validation (type hints se) | FastAPI ke saath aata hai |
| Swagger UI (`/docs`) / ReDoc (`/redoc`) | Auto API docs | FastAPI built-in |
| Postman / Bruno / Thunder Client (VS Code) | GUI se APIs test karna | Optional |

---

## 📝 Complete Revision Notes

**Core concepts:**
- **Client-server:** client request bhejta hai, server response deta hai. **API** = dono ke beech ka "waiter"/contract.
- **HTTP:** request-response protocol. **HTTPS** = HTTP + TLS encryption.
- **DNS:** domain naam → IP address (internet ki phonebook).
- **URL:** `scheme://host:port/path?query#fragment`. Fragment server tak nahi jaata.
- **Request = method + URL + headers + body.** Response = status code + headers + body.
- **Headers:** metadata (`Content-Type`, `Accept`, `Authorization`, `Retry-After`).
- **JSON:** text format; `true/false/null`, double quotes. `json.dumps` / `json.loads`, `resp.json()`.
- **REST:** resources = nouns in URL, action = HTTP method, stateless, sahi status codes.
- **Idempotent:** baar-baar bhejne pe same final state. GET/PUT/DELETE haan, POST nahi.
- **Rate limit / 429:** zyada requests; `Retry-After` maano, exponential backoff.
- **FastAPI:** decorators se routes, type hints se validation, `/docs` free.
- **Pydantic:** `BaseModel` se schema + validation; v2 me `model_dump()`.

**Status codes cheat-sheet:**

| Code | Kab |
|---|---|
| 200 / 201 / 204 | OK / Created (POST) / No Content (DELETE) |
| 301 / 304 | Redirect / cache use karo |
| 400 / 422 | Bad request / validation fail (FastAPI default) |
| 401 / 403 | Pehchaan nahi (auth missing) / permission nahi |
| 404 / 405 | Nahi mila / method allowed nahi |
| 429 | Rate limit, ruk ke retry |
| 500 / 502 / 503 / 504 | Server error / bad gateway / unavailable / gateway timeout |

**Methods:** GET (read) · POST (create) · PUT (full replace) · PATCH (partial) · DELETE.
**Path vs Query vs Body:** pehchaan → path; filter/sort/page → query; create/update data → JSON body. Secrets → headers, kabhi URL nahi.

**`requests` template:**
```python
resp = requests.get(url, params={...}, headers={...}, timeout=10)
resp.raise_for_status()
data = resp.json()
# errors: requests.Timeout, requests.ConnectionError, requests.HTTPError  (parent: RequestException)
```

**Retry rule:** retry on 429, 5xx, timeout, connection error (idempotent requests); NO retry on 400/401/403/404/422. Wait = `Retry-After` ya `2 ** attempt` (+ jitter).

**FastAPI template:**
```python
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
app = FastAPI()
class ItemIn(BaseModel): name: str
@app.get("/items/{item_id}")                   # path param
def read(item_id: int, q: str | None = None):  # q = query param
    raise HTTPException(status_code=404, detail="nahi mila")
@app.post("/items", status_code=status.HTTP_201_CREATED)
def create(item: ItemIn): return item          # body = Pydantic model
# run: uvicorn main:app --reload   → http://127.0.0.1:8000/docs
# test: from fastapi.testclient import TestClient; TestClient(app).get("/items/1")
```

**⚠️ Common galtiyan:**
- `requests` me `timeout` na lagana (program hamesha ke liye latak sakta hai).
- 404/500 pe `requests` exception phenkega, ye maan lena (nahi phenkta; `raise_for_status()` lagao).
- Error pe bhi `200` lautana; `HTTPException` use karo.
- POST ko blindly retry karna (duplicate orders/payments).
- 401/404 pe retry loop chalana.
- API key code me, URL query me, ya GitHub pe.
- `uvicorn main:app` galat folder se chalana (`ModuleNotFoundError`), ya `--reload` production me.
- Pydantic v1 (`.dict()`) aur v2 (`.model_dump()`) mix karna.

**🔑 Yaad rakhne wali 5 baatein:**
1. 4xx = client ki galti (fix karo), 5xx/429 = server side (backoff ke saath retry).
2. Har HTTP call me `timeout`, har response pe status check.
3. REST: URL me nouns, method me verb, response me sahi status code.
4. GET/PUT/DELETE idempotent, POST nahi; retry design isi pe tika hai.
5. FastAPI = type hints + Pydantic = free validation + free `/docs`; tests `TestClient` se.

---

## 🧠 Quiz Time

**Q1.** `https://shop.in/products?cat=books&page=2#reviews` me path, query aur fragment kya hain? Kaunsa server tak nahi jaata?
<details><summary>Answer dekho 👀</summary>

Path `/products`, query `cat=books&page=2`, fragment `reviews`. Fragment browser tak rehta hai, server ko nahi bheja jaata.
</details>

**Q2.** 401 aur 403 me kya fark hai?
<details><summary>Answer dekho 👀</summary>

401 = server ko pata nahi tum kaun ho (credentials missing/galat). 403 = pata hai kaun ho, lekin is cheez ki permission nahi.
</details>

**Q3.** Kaunsi requests network fail hone pe bina soche retry ki ja sakti hain: `GET /orders/5`, `POST /payments`, `DELETE /cart/3`?
<details><summary>Answer dekho 👀</summary>

`GET` aur `DELETE` (idempotent). `POST /payments` retry karne se double payment ho sakta hai; idempotency key ke bina nahi.
</details>

**Q4.** Output kya hoga (server 404 de raha hai)?
```python
r = requests.get("https://api.github.com/users/no-such-user-xyz-123", timeout=10)
print(r.ok, r.status_code)
```
<details><summary>Answer dekho 👀</summary>

`False 404`. `requests` 404 pe exception nahi phenkta; `r.ok` False hota hai. Exception chahiye to `r.raise_for_status()`.
</details>

**Q5.** FastAPI me `def search(q: str, limit: int = 10)` aur route `@app.get("/search")` hai. `/search?limit=5` bhejne pe kya hoga?
<details><summary>Answer dekho 👀</summary>

**422**, kyunki `q` ka default nahi hai to wo required query param hai aur bheja nahi gaya.
</details>

**Q6.** 🐛 Bug dhundho:
```python
API_KEY = "sk-live-12345abcd"
resp = requests.get(f"https://api.example.com/data?key={API_KEY}")
```
<details><summary>Answer dekho 👀</summary>

Teen problems: (1) key hardcoded hai (GitHub pe leak), env var se lo; (2) key URL me hai, logs/history me save hogi, header me bhejo; (3) `timeout` nahi hai.
</details>

**Q7.** `DELETE /notes/7` successful hone pe kaunsa status sabse sahi hai aur kyun?
<details><summary>Answer dekho 👀</summary>

`204 No Content`: kaam ho gaya, body me lautane ko kuch nahi. (`200` with a message bhi chalta hai, lekin 204 REST convention hai.)
</details>

---

## 👾 Boss Fight: Todo/Notes API with FastAPI + SQLite

**Mission:** Ek real-jaisi **Todo API** banao jo data SQLite me save kare (restart pe bhi data rahe), tests ke saath, aur ek chhota client script jo use `requests` se call kare.

**Steps:**
1. `projects/todo-api/` banao: `main.py`, `db.py`, `test_main.py`, `client.py`, `requirements.txt`, `README.md`.
2. `db.py`: SQLite table `todos(id INTEGER PRIMARY KEY, title TEXT NOT NULL, done INTEGER DEFAULT 0, priority TEXT, created_at TEXT)`. Helper functions **parameterized queries** ke saath (Chapter 10!).
3. `main.py` endpoints:
   - `POST /todos` → 201
   - `GET /todos?done=true&priority=high&limit=20` → filters
   - `GET /todos/{id}` → 404 if missing
   - `PUT /todos/{id}`, `PATCH /todos/{id}` (sirf `done` toggle bhi chalega)
   - `DELETE /todos/{id}` → 204
   - `GET /health` → `{"status": "ok"}` (production me load balancers yahi check karte hain)
4. Pydantic: `priority` sirf `"low" | "medium" | "high"` (hint: `Literal["low", "medium", "high"]` from `typing`), `title` 1-200 chars.
5. `test_main.py`: kam se kam 6 tests (create, list filter, 404, 422, update, delete). Tests alag test database file use karein.
6. `client.py`: `requests` se 3 todos banao, list karo, ek ko done mark karo; `timeout` + `raise_for_status()` ke saath.
7. README: setup, `uvicorn main:app --reload`, `/docs` ka screenshot, endpoint table.

**Done ki pehchaan (acceptance criteria):**
- [ ] Server restart ke baad bhi todos bache rehte hain
- [ ] Saare endpoints sahi status codes dete hain (201/200/204/404/422)
- [ ] `pytest` me saare tests pass
- [ ] Koi SQL f-string se nahi bani
- [ ] `/docs` me har endpoint aur model dikhta hai
- [ ] `todo.db` aur `.env` `.gitignore` me

**🌶️ Bonus:**
- Simple API key auth: header `X-API-Key` env var se match na ho to 401 (FastAPI ke `Header` dependency se; docs me "Header Parameters" padho).
- Pagination: `?limit=10&offset=20` + response me `total` count.
- Same API ka ek endpoint `GET /todos/summary` jo SQL `GROUP BY priority` se counts de.

> Project ko `projects/todo-api/` me rakho, README likho, commit + push karo.

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| Browser me URL daalne se page aane tak kya hota hai? | DNS lookup → TCP connection → TLS handshake (HTTPS) → HTTP request → server process karta hai → response (status, headers, body) → browser render karta hai (aur extra resources ki requests). |
| REST kya hai? | API design style: resources URLs se, actions HTTP methods se, stateless requests, standard status codes, aksar JSON. |
| PUT vs PATCH? | PUT poora resource replace karta hai, PATCH sirf diye gaye fields update karta hai. |
| Idempotency kya hai, kyun matter karti hai? | Same request multiple baar = same final state. Retries safe banane ke liye; POST ke liye idempotency keys. |
| 401 vs 403? 400 vs 422? | 401 unauthenticated, 403 unauthorized (permission nahi). 400 generic bad request, 422 syntax theek lekin data validation fail. |
| 429 aaye to kya karoge? | `Retry-After` maano, exponential backoff + jitter, max retries; client side pe rate limit/queue; zarurat ho to higher quota. |
| Query param vs path param vs body? | Path = resource identity, query = filter/sort/pagination, body = create/update data. Secrets headers me. |
| FastAPI kyun? | Type hints se validation (Pydantic), auto OpenAPI docs, async support, kam boilerplate, fast. |
| API key secure kaise rakhoge? | Env vars / secret manager, `.gitignore`, least privilege, rotation, leak pe turant revoke. |

---

## 🌍 Real Duniya me

- **Microservices:** Flipkart/Swiggy jaisi companies me "orders", "payments", "delivery", "notifications" alag-alag services hain jo aapas me REST (ya gRPC) se baat karti hain. Har service ki apni API + docs.
- **GenAI backends (sabse common Level 3-4 architecture):**
  ```
  Web/Mobile app → FastAPI backend (/chat, /ask) → [auth, rate limit, logging]
                                          → LLM API (HTTP POST) + vector DB + SQL DB
  ```
  Frontend kabhi seedha LLM key use nahi karta; key backend me rehti hai.
- **Third-party integrations:** GCCs me internal tools Jira, ServiceNow, Slack, Salesforce ki REST APIs call karke automation karte hain (jaise ticket aate hi Slack pe alert).
- **Webhooks:** "ulta API call": payment complete hone pe Razorpay/Stripe jaisi services **tumhare** server ke URL pe POST bhejti hain. FastAPI endpoint hi webhook receiver banta hai.

---

## 📚 Free Resources

- **MDN Web Docs: HTTP** (overview, methods, status codes): https://developer.mozilla.org/en-US/docs/Web/HTTP
- **FastAPI official tutorial** (step-by-step, bahut badhiya): https://fastapi.tiangolo.com/tutorial/
- **Requests docs (Quickstart)**: https://requests.readthedocs.io/
- **Pydantic docs**: https://docs.pydantic.dev/
- **GitHub REST API docs**: https://docs.github.com/en/rest
- **HTTP status codes** ke liye MDN ka "HTTP response status codes" page (upar wale MDN link me)
- **freeCodeCamp** YouTube: "APIs for Beginners" / "FastAPI course" search karein

---

## ✅ Chapter Checklist

- [ ] Client-server aur request/response cycle samjha sakta hoon
- [ ] URL ke saare hisse pehchaan sakta hoon
- [ ] HTTP methods + CRUD mapping, aur common status codes yaad hain
- [ ] Headers, JSON, REST principles, path vs query vs body
- [ ] Idempotency aur retry ka rishta samjha
- [ ] `requests` se API call: params, headers, timeout, raise_for_status, errors
- [ ] Exponential backoff retry function likh liya
- [ ] API keys env vars se, `.env` gitignored
- [ ] FastAPI: routes, path/query params, Pydantic models, HTTPException, `/docs`
- [ ] TestClient + pytest se API tests
- [ ] Boss Fight (Todo API + SQLite) GitHub pe push

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  🌐 API EXPLORER  UNLOCKED!  🎉
   +200 XP  ·  Chapter L1-CH11 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L1-CH11
git add . && git commit -m "Complete L1-CH11: HTTP, REST aur FastAPI" && git push
```

## ⏭️ Agle Chapter me...

Ab tum APIs ke master ho. 🌐 Lekin ek raaz: jab tum Spotify pe gaana sunte ho aur wo "aisa hi gaana" suggest karta hai, ya jab chatbot tumhare sawal se milta-julta document dhundhta hai, to andar **numbers ki lists** (vectors) ek doosre se "angle" naap rahi hoti hain! 📐 Agle chapter me **vectors aur matrices** ka maths, bina darr ke, cricket aur Bollywood ke examples ke saath. Aur end me banayenge **Movie Taste Matcher**! 🎬

👉 [L1-CH12: Math 1: Vectors aur Matrices](ch12-math-vectors-matrices.md)
