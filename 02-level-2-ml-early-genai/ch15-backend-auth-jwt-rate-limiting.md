# 🔐 L2-CH15: Backend Security: Auth, JWT, Rate Limiting

> ⏱️ **Time:** 4 din (2 ghante/din) · 🏅 **Badge:** 🔐 Gatekeeper · ⭐ **XP:** 4 × 20 + 100 = 180
> 🎯 **Is chapter ke baad tum kar paoge:** authentication aur authorization ka fark (401 vs 403) samajhna, passwords ko **salt + slow hash** (PBKDF2) se store karna, **JWT** ko from scratch banana aur todna, sessions vs tokens ka faisla lena, **OAuth 2.0** (Authorization Code + PKCE, Client Credentials) aur OIDC samajhna, FastAPI me register/login/roles/API keys wala protected API banana, CORS aur API versioning lagana, **BOLA** jaisi #1 API galti pakadna, aur Python me **fixed window, sliding window aur token bucket** rate limiters likh ke LLM apps ke liye per-user **token budget** lagana. Boss Fight: FAQ Brain ko taala lagao!
> 📌 **Pehle ye aana chahiye:** [L1-CH11: HTTP REST FastAPI](../01-level-1-foundation/ch11-http-rest-fastapi.md), [L2-CH13: LLM APIs](ch13-llm-apis-claude-openai-gemini.md), [L2-CH14: Embeddings aur Semantic Search](ch14-embeddings-semantic-search.md)

---

## 🎬 Kahani: Society ka gate aur Ramesh bhaiya 💂

Tumhari society ke gate pe Ramesh bhaiya baithte hain. Dekho woh din bhar kya karte hain:

- Koi aaya: **"Kaun ho? ID dikhao."** 🪪 → Ye hai **Authentication** (tum kaun ho?).
- ID sahi hai. **"Kis flat jaana hai? B-402 ki list me aapka naam hai?"** 📋 → Ye hai **Authorization** (tum kya kar sakte ho?).
- Guest ko **visitor pass** diya: "Valid till 6 PM". Har baar ID nahi dikhani, pass dikhao. ⏰ → Ye hai **token with expiry**.
- Plumber ko sirf **pump room ki chaabi** di, poori building ki nahi. 🔧 → Ye hai **API key with scope**.
- Ek ghante me 50 delivery boys aaye to Ramesh bhaiya bolte hain "ruko, line me aao". 🛵🛵🛵 → Ye hai **rate limiting**.

Ab socho: tumne L2-CH14 ka FAQ Brain aur Claude wala `/answer` endpoint internet pe daal diya, **bina gate ke**. Raat ko kisi ki script ne 1 lakh requests bhej di. Subah: server down, aur Claude ka bill dekh ke aankhon me aansoo. 😭💸 Ya phir: Priya ke private documents Rahul ne URL me ID badal ke padh liye. 😱

Aaj tum apne API ke **Ramesh bhaiya** banoge: passwords sahi se store karna, JWT, OAuth, API keys, CORS, aur khud ke likhe rate limiters. 🔐

> ⚠️ **Zaroori baat:** Aaj hum kai cheezein **samajhne ke liye from scratch** banayenge (JWT, hashing). Production me tested libraries use karo (PyJWT, argon2-cffi, ya auth provider). "Apna crypto khud mat likho" security ka pehla niyam hai. 🙏

---

## 📅 Day 1: Authentication vs Authorization + Password Hashing 🔑

### 📖 Samjho

**Do alag sawal, do alag errors:**

| | Authentication (AuthN) | Authorization (AuthZ) |
|---|---|---|
| Sawal | Tum **kaun** ho? | Tum **kya** kar sakte ho? |
| Example | Username + password, OTP, "Login with Google" | Sirf admin `/admin/stats` dekh sakta hai |
| Fail hone pe | **401 Unauthorized** (naam confusing hai, matlab "unauthenticated") | **403 Forbidden** (pehchaan liya, lekin permission nahi) |
| Kab hota hai | Pehle | AuthN ke baad |

**Password kaise store karein? Ek seedhi (ladder):**

| Tareeka | Kya hota hai | Verdict |
|---|---|---|
| Plain text | DB leak = sabke passwords leak (aur log files me bhi!) | ❌❌ |
| Encryption | Key bhi leak hui to sab wapas decrypt | ❌ |
| `sha256(password)` | **Bahut fast** (GPU pe arbon guesses/second), aur same password = same hash ("123456" ka hash duniya ko pata hai: rainbow tables) | ❌ |
| `sha256(salt + password)` | Salt se rainbow tables khatam, lekin abhi bhi fast | ⚠️ |
| **Salt + slow hash (KDF)** | Har guess jaan-boojh ke mehenga: **Argon2id**, scrypt, bcrypt, PBKDF2 | ✅ |

Key terms:
- **Salt:** har user ka **alag random** value (16 bytes), hash ke saath hi store hota hai. Secret nahi hai! Kaam: same password wale do users ke hash alag ho jaayein, aur pre-computed tables bekaar.
- **Slow hash / KDF (Key Derivation Function):** hash ko hazaaron-laakhon baar dohraata hai (PBKDF2 me `iterations`). Tumhare login me 0.4 second user ko nahi khalta, lekin attacker ke crore guesses me khalta hai. 🐢
- **OWASP** ka Password Storage Cheat Sheet pehli choice **Argon2id** bataata hai; PBKDF2-HMAC-SHA256 ke liye **600,000 iterations** (ye number time ke saath badhta hai, cheat sheet pe verify karein). PBKDF2 Python ke `hashlib` me built-in hai, isliye aaj wahi.
- **Constant-time compare:** `a == b` pehla alag character milte hi ruk jaata hai. Response time naap ke attacker andaza laga sakta hai (**timing attack**). Isliye `hmac.compare_digest`.
- **Format:** `algo$iterations$salt$hash` store karo, taaki kal iterations badhao to purane hash bhi verify ho sakein.

### 💻 Code karo

```python
import hashlib
import hmac
import os

ITERATIONS = 600_000          # OWASP cheat sheet ka current number verify karo


def hash_password(password: str) -> str:
    salt = os.urandom(16)                                   # har user ka alag random salt
    dk = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, ITERATIONS)
    return f"pbkdf2_sha256${ITERATIONS}${salt.hex()}${dk.hex()}"


def verify_password(password: str, stored: str) -> bool:
    algo, iters, salt_hex, hash_hex = stored.split("$")
    dk = hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt_hex), int(iters))
    return hmac.compare_digest(dk.hex(), hash_hex)          # constant-time compare


h1 = hash_password("chai@123")
h2 = hash_password("chai@123")
print("Stored format :", h1.split("$")[0], "| parts:", len(h1.split("$")))
print("Same password, same hash?", h1 == h2)                # salt alag → hash alag
print("Sahi password :", verify_password("chai@123", h1))
print("Galat password:", verify_password("chai@124", h1))
```

**Output:**
```
Stored format : pbkdf2_sha256 | parts: 4
Same password, same hash? False
Sahi password : True
Galat password: False
```

Dhyan do: **same password ka hash do baar alag aaya** (salt ki wajah se), phir bhi verify sahi kaam karta hai, kyunki salt stored string me hi hai. ✅

Ab dekho "slow" ka matlab kya hai:

```python
import hashlib
import time

pw = b"chai@123"
t = time.perf_counter()
for _ in range(100_000):
    hashlib.sha256(pw).digest()
fast = (time.perf_counter() - t) / 100_000

t = time.perf_counter()
hashlib.pbkdf2_hmac("sha256", pw, b"0123456789abcdef", 600_000)
slow = time.perf_counter() - t

print(f"sha256 ek guess      : {fast * 1e6:.2f} µs")
print(f"pbkdf2 ek guess      : {slow * 1000:.0f} ms")
print(f"1 crore guesses, sha256: {fast * 1e7:.0f} sec")
print(f"1 crore guesses, pbkdf2: {slow * 1e7 / 86400:.0f} din (ek CPU core pe)")
```

**Output (humare laptop pe; tumhare numbers alag honge):**
```
sha256 ek guess      : 1.05 µs
pbkdf2 ek guess      : 405 ms
1 crore guesses, sha256: 11 sec
1 crore guesses, pbkdf2: 47 din (ek CPU core pe)
```

Ek crore common passwords try karna: plain sha256 me **11 second**, PBKDF2 me **47 din**. Aur asli attacker GPU use karta hai, jahan sha256 aur bhi kayi guna tez hai. Isliye "fast hash" password ke liye dushman hai. 🐢 > 🐇

### 🧪 Khud karo (Mission)

- [ ] `needs_rehash(stored)` likho: agar stored iterations `ITERATIONS` se kam hain to `True`. Login successful hone pe naya hash save karo (users ko pata bhi nahi chalega, security upgrade ho gayi)
- [ ] Password policy: minimum 8 characters (NIST guidelines length pe zor deti hain, ajeeb symbols ke rules pe nahi), aur 20 common passwords ("123456", "password", "qwerty", "india@123"...) ki list se reject karo
- [ ] **Pepper** jodo: pehle `hmac.new(PEPPER, password, "sha256")`, phir PBKDF2. Pepper DB me nahi, env var me rakhoge. Socho: DB leak hua lekin server nahi, to kya fayda?
- [ ] 🌶️ `pip install argon2-cffi` karke Argon2id hash banao (`PasswordHasher().hash(...)`), uska format dekho (`$argon2id$v=19$m=...`) aur PBKDF2 se speed compare karo. ⚠️ API verify karein

> 💡 **Pro tip:** Password kabhi **log mat karo**, galti se bhi. `print(request.json())` debugging ke time pe login body bhi print kar deta hai, aur woh logs mahino tak padhe rehte hain. Logging me `password` jaise fields mask karo. 🙈

✅ **Day 1 done?** → `python tracker/progress.py log L2-CH15 1 "authn vs authz, salt + PBKDF2, constant-time compare"` 🔥

---

## 📅 Day 2: Sessions vs Tokens, JWT andar se, OAuth 2.0 🎫

### 📖 Samjho

Login ke baad har request pe password nahi bhejte. Server tumhe ek "visitor pass" deta hai. Do tareeke:

| | Session (stateful) | Token / JWT (stateless) |
|---|---|---|
| Client ko kya milta hai | Random `session_id` (cookie me) | Signed token, jisme claims (user, role, expiry) andar likhe hain |
| Server pe kya rakhna padta hai | Session store (DB/Redis): `session_id → user` | Sirf secret / public key |
| Logout / revoke | Store se delete: **turant** | Mushkil! Short expiry + refresh token + denylist |
| Scale | Saare servers ko shared store chahiye | Koi bhi server khud verify kar le |
| Kahan best | Classic web apps (same domain) | APIs, mobile apps, microservices |

**JWT (JSON Web Token)** = `header.payload.signature`, teeno **base64url** me, dots se jude:
- **Header:** `{"alg": "HS256", "typ": "JWT"}`
- **Payload (claims):** `sub` (user), `exp` (expiry), `iat` (issued at), `iss` (issuer), `aud` (audience), `jti` (token id), plus apne claims jaise `role`.
- **Signature:** `HMAC_SHA256(secret, header + "." + payload)`. Payload me ek bhi character badla to signature match nahi karega.

⚠️ **Sabse badi galatfehmi:** JWT **encoded** hai, **encrypted nahi**. Payload koi bhi padh sakta hai! Password, Aadhaar, salary kabhi JWT me mat daalo.

**Signing algorithms:**
- **HS256:** ek hi shared secret se sign aur verify. Ek service ke liye simple.
- **RS256 / ES256:** **private key** se sign, **public key** se verify. Bahut saari services verify karein lekin sign sirf auth server kare (Google, Auth0 jaise providers apni public keys JWKS URL pe dete hain).

**JWT ke famous hamle:**
- `"alg": "none"`: purani libraries bina signature ke token maan leti thi.
- **Algorithm confusion:** RS256 ki public key ko HS256 secret bana ke token sign karna.
- **Weak secret:** "secret123" jaisa HS256 secret offline brute-force ho jaata hai.
- **Bachaav:** verify karte waqt `algorithms=["HS256"]` **fix** karo (token ke header pe bharosa mat karo), secret 32+ random bytes (`secrets.token_urlsafe(32)`), aur `exp` hamesha.

**Access + refresh token:** access token chhota (5-15 min, har request pe), refresh token lamba (din/hafte, sirf naya access lene ke liye, rotate karo). Access token chori hua to nuksaan 15 minute tak hi.

**Browser me token kahan rakhein?** `HttpOnly + Secure + SameSite` cookie (JavaScript padh nahi sakta, XSS se bachaav; CSRF ka dhyan rakhna padta hai) vs `localStorage` (aasaan, lekin XSS hua to token chori). Web apps ke liye aksar HttpOnly cookie behtar maana jaata hai.

### 💻 Code karo

JWT ko **from scratch** banao, taaki koi jaadu na lage:

```python
import base64
import hashlib
import hmac
import json

SECRET = b"dev-only-secret-change-me-32-bytes-min!"   # asli app me env var se, kabhi git me nahi


def b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode()


def b64url_decode(s: str) -> bytes:
    return base64.urlsafe_b64decode(s + "=" * (-len(s) % 4))


def jwt_encode(payload: dict) -> str:
    header = {"alg": "HS256", "typ": "JWT"}
    signing_input = f"{b64url(json.dumps(header, separators=(',', ':')).encode())}." \
                    f"{b64url(json.dumps(payload, separators=(',', ':')).encode())}"
    sig = hmac.new(SECRET, signing_input.encode(), hashlib.sha256).digest()
    return f"{signing_input}.{b64url(sig)}"


def jwt_decode(token: str, now: int) -> dict:
    header_b64, payload_b64, sig_b64 = token.split(".")
    expected = hmac.new(SECRET, f"{header_b64}.{payload_b64}".encode(), hashlib.sha256).digest()
    if not hmac.compare_digest(expected, b64url_decode(sig_b64)):
        raise ValueError("invalid signature")
    payload = json.loads(b64url_decode(payload_b64))
    if payload["exp"] < now:
        raise ValueError("token expired")
    return payload


NOW = 1_765_000_000                             # fixed "abhi" ka time (demo ke liye)
token = jwt_encode({"sub": "priya", "role": "user", "iat": NOW, "exp": NOW + 15 * 60})
h, p, s = token.split(".")
print("parts:", len(token.split(".")), "| header:", b64url_decode(h).decode())
print("payload (koi bhi padh sakta hai!):", b64url_decode(p).decode())
print("verify now      :", jwt_decode(token, now=NOW + 60))

tampered = json.loads(b64url_decode(p))
tampered["role"] = "admin"                       # 😈 role badal diya
fake = f"{h}.{b64url(json.dumps(tampered, separators=(',', ':')).encode())}.{s}"
for label, tok, t in [("tampered role   ", fake, NOW + 60), ("after 20 minutes", token, NOW + 20 * 60)]:
    try:
        jwt_decode(tok, now=t)
    except ValueError as e:
        print(f"{label}: ❌ {e}")
```

**Output:**
```
parts: 3 | header: {"alg":"HS256","typ":"JWT"}
payload (koi bhi padh sakta hai!): {"sub":"priya","role":"user","iat":1765000000,"exp":1765000900}
verify now      : {'sub': 'priya', 'role': 'user', 'iat': 1765000000, 'exp': 1765000900}
tampered role   : ❌ invalid signature
after 20 minutes: ❌ token expired
```

Teen sabak:
1. Payload **bina secret ke padh liya** (line 2). JWT me raaz mat rakho.
2. Priya ne role `admin` kar diya, lekin **signature toot gaya**, kyunki naye payload ka HMAC banane ke liye secret chahiye. 🛡️
3. 15 minute baad token **expire**. Chori bhi hua to nuksaan seemit.

**OAuth 2.0: "Login with Google" ke peeche kya hai?** 🌐

Problem: ChaiKart app ko tumhare Google Calendar me ek event daalna hai. Tum apna **Google password** ChaiKart ko doge? Bilkul nahi! OAuth 2.0 = **delegated authorization**: Google tumse poochhta hai "ChaiKart ko sirf calendar access dein?", aur ChaiKart ko ek **limited (scope wala), expire hone wala token** milta hai.

4 kirdaar:
- **Resource Owner:** tum (user)
- **Client:** ChaiKart app
- **Authorization Server:** Google ka login/consent server
- **Resource Server:** Google Calendar API

**OIDC (OpenID Connect)** = OAuth 2.0 + identity. OAuth "kya access mile" bataata hai; OIDC ek **ID token** (JWT) bhi deta hai jo bataata hai "user kaun hai" (email, naam). "Login with Google" asal me OIDC hai.

**Kaunsa flow kab?**

| Flow | Kab | Example |
|---|---|---|
| **Authorization Code + PKCE** | Jahan user login karta hai: web, mobile, SPA | "Login with GitHub" |
| **Client Credentials** | Machine-to-machine, koi user nahi | Nightly job tumhari reporting API call kare |
| Implicit, Password grant | Purane, OAuth 2.1 drafts me hata diye gaye | ❌ naye code me mat use karo |

**Authorization Code + PKCE ka flow:**
```
ChaiKart App                                   Google (Authorization Server)
1. verifier = random string; challenge = BASE64URL(SHA256(verifier))
2. ── browser redirect: /authorize?client_id&redirect_uri&scope&state&code_challenge ──►
3.                                             User login + "Allow" ✅
4. ◄── redirect wapas: redirect_uri?code=abc&state=xyz ──
5. ── POST /token: code + code_verifier ──►
6.                                             SHA256(verifier) == challenge? ✅
7. ◄── access_token (+ id_token, refresh_token) ──
8. ── GET /calendar  (Authorization: Bearer access_token) ──► Resource Server
```

- **PKCE kyun?** Mobile phone pe koi malicious app step 4 ka `code` chura le, to bhi uske paas `verifier` nahi hai, token nahi milega. 🔒
- **`state` kyun?** Random value jo wapas match karte ho: CSRF se bachaav (kisi aur ka login tumhare session me na chipak jaaye).

PKCE ka challenge kaise banta hai:

```python
import base64
import hashlib
import secrets


def pkce_challenge(verifier: str) -> str:
    digest = hashlib.sha256(verifier.encode("ascii")).digest()
    return base64.urlsafe_b64encode(digest).rstrip(b"=").decode()


# RFC 7636 (PKCE spec) ka example verifier
verifier = "dBjftJeZ4CVP-mB92K27uhbUJU1p1r_wW1gFWFOEjXk"
print("code_challenge:", pkce_challenge(verifier))

new_verifier = secrets.token_urlsafe(32)           # asli app me har login pe naya random
print("random verifier length:", len(new_verifier))
```

**Output:**
```
code_challenge: E9Melhoa2OwvFrEMTJguCHaoeK1t8URWbuGJSstw-cM
random verifier length: 43
```

Ye challenge **RFC 7636 ke example se exact match** karta hai. Tumhara code spec ke hisaab se sahi hai! ✅ (Verifier 43-128 characters ka hona chahiye; `token_urlsafe(32)` 43 deta hai.)

### 🧪 Khud karo (Mission)

- [ ] `jwt_decode` me `iss` aur `aud` check jodo: `aud` "chaikart-api" na ho to reject. Doosri service ke liye bana token tumhari API pe kaam nahi karna chahiye
- [ ] `jti` (random id) claim jodo aur `REVOKED = set()` denylist banao: logout = `jti` denylist me. Socho: denylist kitni badi hogi agar tokens 15 min me expire hote hain?
- [ ] `pip install pyjwt` karke `jwt.encode(payload, SECRET, algorithm="HS256")` se token banao aur apne `jwt_decode` se verify karo. Ulta bhi try karo. Dono match hue?
- [ ] 🌶️ `cryptography` library se RSA key pair banao, PyJWT se **RS256** token sign (private key) aur verify (public key) karo. Phir header ka `alg` "HS256" karke public key ko secret ki tarah use karne ki koshish karo: PyJWT kya bolta hai? ⚠️ API verify karein

> 💡 **Pro tip:** jwt.io jaisi websites pe **production token** kabhi paste mat karo; woh kisi ke account ka asli access hai. Debug ke liye local `b64url_decode` hi kaafi hai. 🕵️

✅ **Day 2 done?** → `python tracker/progress.py log L2-CH15 2 "JWT from scratch, sessions vs tokens, OAuth + PKCE"` 🔥

---

## 📅 Day 3: FastAPI Protected API: login, roles, API keys, CORS, versioning 🛡️

### 📖 Samjho

**FastAPI dependencies = gatekeepers.** `Depends(current_user)` endpoint ke aage ek guard bitha deta hai. Guards ki chain bana sakte ho:

```
request ──► current_user (token valid?) ──► require_role("admin") ──► rate_limited ──► endpoint
               ❌ 401                          ❌ 403                    ❌ 429
```

**Rules jo aaj code me dikhenge:**
- **Generic login error:** "invalid username or password". Agar bologe "ye username exist nahi karta", to attacker valid usernames ki list bana lega (**user enumeration**).
- **API keys** (machine clients ke liye: website widget, partner company):
  - Random aur lambi (`secrets.token_urlsafe(24)` = 192 bits).
  - **Prefix** jaise `ck_live_`: leak hone pe GitHub secret scanning jaise tools pehchaan sakein, aur support team ko pata chale kaunsi key hai.
  - DB me **sirf hash** (yahan plain sha256 theek hai, kyunki key random aur lambi hai, password jaisi weak nahi).
  - User ko **sirf ek baar** dikhao; scopes, rotation aur revoke ka system rakho.
- **API versioning:** `/v1/...` URL prefix sabse simple aur common. Breaking change aaye to `/v2`, aur `/v1` ko deprecation date ke saath kuch mahine chalao. Mobile apps ke purane versions saalon chalte hain!
- **CORS (Cross-Origin Resource Sharing):** browser ka rule. `evil-site.example` ka JavaScript tumhari API call kare, to browser pehle **preflight** (`OPTIONS`) se poochhta hai "kya ye origin allowed hai?". ⚠️ **CORS authentication nahi hai!** Curl, Postman, Python scripts pe CORS lagta hi nahi. Ye sirf **browser me baithe user** ko doosri websites se bachata hai.
- **OWASP API Security Top 10 (2023)** me **#1 hai BOLA** (Broken Object Level Authorization): user login hai, lekin URL me ID badal ke kisi aur ka object padh leta hai. Har object fetch pe **ownership check** zaroori. (Neeche Bug dhundho me dekhoge.)

Install: `pip install fastapi uvicorn pyjwt httpx` (`httpx` TestClient ke liye).

### 💻 Code karo

Pehle Day 4 wali `ratelimit.py` file chahiye hogi (`TokenBucket` class). Woh Day 4 ke code me hai; abhi copy karke same folder me rakh lo. Ab `app.py`:

```python
import hashlib
import hmac
import os
import secrets
import time

import jwt                                              # pip install pyjwt
from fastapi import APIRouter, Depends, FastAPI, Header, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from pydantic import BaseModel

from ratelimit import TokenBucket

JWT_SECRET = os.getenv("JWT_SECRET", "dev-only-secret-change-me-32-bytes-min!")  # prod: env var, 32+ random bytes
ACCESS_MINUTES = 15

app = FastAPI(title="ChaiKart Secure API")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000"],   # sirf apna frontend
                   allow_methods=["GET", "POST"], allow_headers=["Authorization", "Content-Type"])
v1 = APIRouter(prefix="/v1")                            # API versioning

USERS = {}                                              # username → {"pw": hash, "role": ...} (demo: memory)
API_KEYS = {}                                           # sha256(key) → client name
limiter = TokenBucket(capacity=3, rate=0.01)            # demo: 3 ka burst, phir bahut dheere refill


def hash_password(pw: str) -> str:
    salt = os.urandom(16)
    dk = hashlib.pbkdf2_hmac("sha256", pw.encode(), salt, 600_000)
    return f"{salt.hex()}${dk.hex()}"


def verify_password(pw: str, stored: str) -> bool:
    salt_hex, hash_hex = stored.split("$")
    dk = hashlib.pbkdf2_hmac("sha256", pw.encode(), bytes.fromhex(salt_hex), 600_000)
    return hmac.compare_digest(dk.hex(), hash_hex)


class Credentials(BaseModel):
    username: str
    password: str


@v1.post("/register", status_code=201)
def register(c: Credentials):
    if c.username in USERS:
        raise HTTPException(409, "username already exists")
    USERS[c.username] = {"pw": hash_password(c.password), "role": "admin" if c.username == "admin" else "user"}
    return {"username": c.username}


@v1.post("/login")
def login(c: Credentials):
    user = USERS.get(c.username)
    if not user or not verify_password(c.password, user["pw"]):
        raise HTTPException(401, "invalid username or password")     # kaunsa galat hai, mat batao
    now = int(time.time())
    token = jwt.encode({"sub": c.username, "role": user["role"], "iat": now,
                        "exp": now + ACCESS_MINUTES * 60}, JWT_SECRET, algorithm="HS256")
    return {"access_token": token, "token_type": "bearer"}


def current_user(creds: HTTPAuthorizationCredentials = Depends(HTTPBearer(auto_error=False))):
    if creds is None:
        raise HTTPException(401, "missing token")
    try:
        return jwt.decode(creds.credentials, JWT_SECRET, algorithms=["HS256"])   # algorithm fix karo!
    except jwt.ExpiredSignatureError:
        raise HTTPException(401, "token expired")
    except jwt.InvalidTokenError:
        raise HTTPException(401, "invalid token")


def require_role(role: str):
    def checker(user=Depends(current_user)):
        if user["role"] != role:
            raise HTTPException(403, "forbidden")                    # pehchaana, lekin permission nahi
        return user
    return checker


def rate_limited(user=Depends(current_user)):
    if not limiter.allow(user["sub"], time.monotonic()):
        raise HTTPException(429, "too many requests", headers={"Retry-After": "60"})
    return user


@v1.get("/me")
def me(user=Depends(current_user)):
    return {"username": user["sub"], "role": user["role"]}


@v1.post("/ask")
def ask(user=Depends(rate_limited)):
    return {"answer": f"Hi {user['sub']}, (yahan LLM call hogi)"}


@v1.get("/admin/stats")
def admin_stats(user=Depends(require_role("admin"))):
    return {"users": len(USERS)}


def create_api_key(client: str) -> str:
    key = "ck_live_" + secrets.token_urlsafe(24)                     # sirf ek baar dikhao
    API_KEYS[hashlib.sha256(key.encode()).hexdigest()] = client      # store sirf hash
    return key


def api_client(x_api_key: str | None = Header(default=None)):
    client = API_KEYS.get(hashlib.sha256((x_api_key or "").encode()).hexdigest())
    if client is None:
        raise HTTPException(401, "invalid API key")
    return client


@v1.get("/search")
def search(q: str, client: str = Depends(api_client)):
    return {"client": client, "q": q, "results": []}


app.include_router(v1)
```

⚠️ Demo shortcuts jo production me **nahi** chalenge: `USERS` memory me hai (restart = sab gaya; asli me DB, L1-CH10), aur "admin" username se admin role milna sirf demo hai (asli me role DB me seed script se). Secret 32+ bytes ka isliye rakha kyunki PyJWT chhote HMAC key pe `InsecureKeyLengthWarning` deta hai. Production secret: `python -c "import secrets; print(secrets.token_urlsafe(32))"` → env var.

Ab server chalaye bina **TestClient** se gate test karo:

```python
from fastapi.testclient import TestClient

from app import app, create_api_key

c = TestClient(app)
print("register    :", c.post("/v1/register", json={"username": "priya", "password": "chai@123"}).status_code)
print("bad login   :", c.post("/v1/login", json={"username": "priya", "password": "galat"}).json())
token = c.post("/v1/login", json={"username": "priya", "password": "chai@123"}).json()["access_token"]
auth = {"Authorization": f"Bearer {token}"}

print("/me no token:", c.get("/v1/me").status_code)
print("/me         :", c.get("/v1/me", headers=auth).json())
print("/admin      :", c.get("/v1/admin/stats", headers=auth).status_code, "(user hai, admin nahi)")
print("/ask x4     :", [c.post("/v1/ask", headers=auth).status_code for _ in range(4)])

key = create_api_key("faq-widget")
print("/search key :", c.get("/v1/search", params={"q": "refund"}, headers={"X-API-Key": key}).json())
print("/search bad :", c.get("/v1/search", params={"q": "refund"}, headers={"X-API-Key": "ck_live_fake"}).status_code)
```

**Output:**
```
register    : 201
bad login   : {'detail': 'invalid username or password'}
/me no token: 401
/me         : {'username': 'priya', 'role': 'user'}
/admin      : 403 (user hai, admin nahi)
/ask x4     : [200, 200, 200, 429]
/search key : {'client': 'faq-widget', 'q': 'refund', 'results': []}
/search bad : 401
```

Har line ek gate hai: bina token **401**, user ka admin page **403**, 3 ke burst ke baad **429**, galat API key **401**. 🛡️

Ab CORS preflight dekho (browser yahi `OPTIONS` request bhejta hai):

```python
from fastapi.testclient import TestClient

from app import app

c = TestClient(app)
for origin in ["http://localhost:3000", "https://evil-site.example"]:
    r = c.options("/v1/me", headers={"Origin": origin, "Access-Control-Request-Method": "GET"})
    print(f"{origin:<28} preflight={r.status_code} allow-origin={r.headers.get('access-control-allow-origin')}")
```

**Output:**
```
http://localhost:3000        preflight=200 allow-origin=http://localhost:3000
https://evil-site.example    preflight=400 allow-origin=None
```

Apna frontend allowed, evil-site ka browser request rok dega. Lekin yaad rakho: evil-site wala **curl** se phir bhi call kar sakta hai. Asli taala JWT/API key + rate limit hai; CORS sirf browser users ki suraksha. 🌐

### 🐛 Bug dhundho

Ye endpoint `app.py` me joda gaya. Login bhi zaroori hai. Phir bhi bahut bada bug hai:

```python
DOCS = {101: {"owner": "priya", "text": "Priya ki salary slip"},
        102: {"owner": "rahul", "text": "Rahul ka resume"}}


@v1.get("/docs/{doc_id}")
def get_doc(doc_id: int, user=Depends(current_user)):
    doc = DOCS.get(doc_id)
    if doc is None:
        raise HTTPException(404, "not found")
    return doc
```

<details><summary>Answer dekho 👀</summary>

**BOLA!** Authentication ✅ hai (login chahiye), lekin authorization ❌: ownership check hi nahi. Priya `/v1/docs/102` maang ke Rahul ka resume padh legi, aur IDs ek-ek badha ke saare documents. 😱

Fix:
```python
    doc = DOCS.get(doc_id)
    if doc is None or doc["owner"] != user["sub"]:
        raise HTTPException(404, "not found")     # 403 nahi, 404: doc exist karta hai ye bhi mat batao
    return doc
```
DB me aur behtar: query hi `WHERE id = ? AND owner = ?`. Sequential IDs ki jagah UUIDs guess karna mushkil banate hain, lekin **UUID authorization ka replacement nahi hai**. Ownership check hamesha.
</details>

### 🧪 Khud karo (Mission)

- [ ] **Refresh token:** `/v1/login` access (15 min) + refresh (7 din, claim `"type": "refresh"`) de; `/v1/refresh` naya access de. Test karo: refresh token ko `/v1/me` pe bhejo to reject ho
- [ ] Upar wala BOLA bug app me jodo, TestClient se exploit dikhao (Priya → doc 102), phir fix karo aur test se saabit karo ki ab 404 aata hai
- [ ] Admin-only `POST /v1/keys` endpoint: naya API key banaye aur **sirf ek baar** return kare; `DELETE /v1/keys/{prefix}` revoke kare
- [ ] 🌶️ `/v2/me` banao jo extra field `member_since` de, aur `/v1/me` ke response me `Deprecation` aur `Sunset` headers jodo (FastAPI me `Response` parameter se headers set hote hain). ⚠️ Header format verify karein

> 💡 **Pro tip:** Security ke **tests** likho: "bina token 401", "user token se admin 403", "doosre ka doc 404", "flood pe 429". Refactor ke baad koi galti se `Depends` hata de, to test turant chillayega. Gate band rehna chahiye, hamesha. 🚨

✅ **Day 3 done?** → `python tracker/progress.py log L2-CH15 3 "FastAPI login + roles + API keys + CORS + BOLA fix"` 🔥

---

## 📅 Day 4: Rate Limiting + LLM Token Budget 🚦

### 📖 Samjho

**Rate limiting kyun?**
- **Brute force:** login pe crore password guesses.
- **Scraping / DoS:** koi tumhara poora data kheench le, ya server gira de.
- **Fair use:** ek user sabka hissa na kha jaaye.
- **💸 LLM apps me paisa:** har request = tokens = rupaye. Bina limit ka LLM endpoint = khula ATM.

**Algorithms:**

| Algorithm | Kaise kaam karta hai | 👍 | 👎 |
|---|---|---|---|
| **Fixed window** | Har 10 second ka ek counter (`key + window number`) | Simple, kam memory (Redis `INCR` + `EXPIRE`) | **Boundary burst:** window ke end aur next ke start pe 2× limit |
| **Sliding window log** | Pichle 10 second ki har request ka timestamp | Exact | Memory = requests ki ginti |
| **Sliding window counter** | Pichle aur current window ka weighted count | Kam memory, lagbhag exact | Approximate |
| **Token bucket** | Bucket me tokens, fixed rate se refill; request = token kharch | Burst allow + average rate control; **cost variable** ho sakti hai | Thoda complex |
| **Leaky bucket** | Queue jo constant rate pe khaali hoti hai | Smooth output | Requests ko wait karna padta hai |

**Limit lagne pe:** `429 Too Many Requests` + `Retry-After` header. Achhe clients (L2-CH13 ka retry code) isko respect karte hain.

**Limit kis cheez pe (key)?**
- **Per user** (JWT `sub`): logged-in endpoints.
- **Per API key:** machine clients, plans ke hisaab se (free 20/min, pro 200/min).
- **Per IP:** login jaise anonymous endpoints. ⚠️ College wifi/NAT me sab ek IP pe hote hain; `X-Forwarded-For` header fake kiya ja sakta hai, sirf apne trusted proxy ki value maano.

**Bahut saare servers?** Memory wala limiter har process me alag hai: 4 workers = 4× limit! Shared store (**Redis**, atomic operations) ya gateway level (Nginx, Cloudflare, API Gateway) pe limit lagao.

**LLM-specific twist:** requests ginna kaafi nahi. Ek request 100 tokens ki, doosri 1,00,000 ki! Isliye **token budget**: token bucket me `cost = estimated tokens`. Saath me `max_tokens` cap, input size limit (L2-CH13 ka `count_tokens`), aur per-user daily ₹ cap. Anthropic API bhi khud limits lagata hai (requests aur input/output tokens per minute); unke docs ke mutabiq capacity fixed reset ki jagah continuously replenish hoti hai, token bucket jaisi (verify karein). Tumhara limit unke limit se **pehle** lage, taaki ek user poore app ka quota na kha jaye.

### 💻 Code karo

`ratelimit.py`, teen algorithms, sab `allow(key, now)` wale same interface ke saath (`now` bahar se aata hai, taaki test me time control kar sakein):

```python
from collections import defaultdict, deque


class FixedWindow:
    """Har `window` seconds ke 'dabbe' me max `limit` requests."""

    def __init__(self, limit, window):
        self.limit, self.window = limit, window
        self.counts = defaultdict(int)

    def allow(self, key, now):
        bucket = (key, int(now // self.window))
        if self.counts[bucket] >= self.limit:
            return False
        self.counts[bucket] += 1
        return True


class SlidingWindowLog:
    """Pichle `window` seconds ki har request ka timestamp yaad rakho."""

    def __init__(self, limit, window):
        self.limit, self.window = limit, window
        self.logs = defaultdict(deque)

    def allow(self, key, now):
        log = self.logs[key]
        while log and log[0] <= now - self.window:     # purane timestamps hatao
            log.popleft()
        if len(log) >= self.limit:
            return False
        log.append(now)
        return True


class TokenBucket:
    """Bucket me max `capacity` tokens; har second `rate` naye tokens; har request 1 token."""

    def __init__(self, capacity, rate):
        self.capacity, self.rate = capacity, rate
        self.state = {}                                 # key → (tokens, last_time)

    def allow(self, key, now, cost=1):
        tokens, last = self.state.get(key, (self.capacity, now))
        tokens = min(self.capacity, tokens + (now - last) * self.rate)   # refill
        if tokens < cost:
            self.state[key] = (tokens, now)
            return False
        self.state[key] = (tokens - cost, now)
        return True
```

Token bucket ki khoobi: tokens har request pe **lazily** refill hote hain (`(now - last) * rate`), koi background timer nahi chahiye. Ab teeno ko aazmao:

```python
from ratelimit import FixedWindow, SlidingWindowLog, TokenBucket

# Limit: 5 requests / 10 seconds. Ek user 9.0s pe 5 aur 10.5s pe 5 requests bhejta hai.
times = [9.0] * 5 + [10.5] * 5
for name, limiter in [("FixedWindow", FixedWindow(5, 10)), ("SlidingWindowLog", SlidingWindowLog(5, 10))]:
    allowed = sum(limiter.allow("priya", t) for t in times)
    print(f"{name:<17} 1.5 second me allowed: {allowed}/10")

bucket = TokenBucket(capacity=5, rate=0.5)     # burst 5, phir 1 request / 2 sec
pattern = [0, 0, 0, 0, 0, 0, 1, 2, 4, 4]
print("TokenBucket:", [("✅" if bucket.allow("priya", t) else "❌") + f"@{t}s" for t in pattern])
```

**Output:**
```
FixedWindow       1.5 second me allowed: 10/10
SlidingWindowLog  1.5 second me allowed: 5/10
TokenBucket: ['✅@0s', '✅@0s', '✅@0s', '✅@0s', '✅@0s', '❌@0s', '❌@1s', '✅@2s', '✅@4s', '❌@4s']
```

Samjho kya hua:
- **FixedWindow 10/10:** 9.0s wali requests window 0 (0-10s) me, 10.5s wali window 1 (10-20s) me. Dono dabbe naye, to **1.5 second me 10 requests** nikal gayi, limit 5 thi! Yahi boundary burst hai. 😬
- **SlidingWindowLog 5/10:** 10.5s pe pichle 10 second me already 5 hain, to baaki reject. Exact. ✅
- **TokenBucket:** 5 ka burst ✅, 6th ❌ (bucket khaali). 1s pe sirf 0.5 token bana: ❌. 2s pe 1 token: ✅. 4s pe 1 token: ek ✅, doosra ❌. Average 1 request / 2 sec, burst ki chhoot ke saath. 🪣

Ab LLM ke liye **per-user token budget**, wahi `TokenBucket`, bas `cost` = tokens:

```python
from ratelimit import TokenBucket

# Har user ka LLM budget: 20,000 tokens ka bucket, har second 2 tokens refill (~1.7 lakh/din)
budget = TokenBucket(capacity=20_000, rate=2)


def ask_llm(user, now, est_tokens):
    if not budget.allow(user, now, cost=est_tokens):
        tokens_left, _ = budget.state[user]
        return f"❌ budget khatam (bacha: {tokens_left:,.0f})"
    return f"✅ {est_tokens:,} tokens"


calls = [("priya", 0, 6_000), ("priya", 10, 6_000), ("priya", 20, 6_000),
         ("priya", 30, 6_000), ("rahul", 30, 6_000), ("priya", 3_000, 6_000)]
for user, t, est in calls:
    print(f"t={t:>5}s {user:<6} → {ask_llm(user, t, est)}")
```

**Output:**
```
t=    0s priya  → ✅ 6,000 tokens
t=   10s priya  → ✅ 6,000 tokens
t=   20s priya  → ✅ 6,000 tokens
t=   30s priya  → ❌ budget khatam (bacha: 2,060)
t=   30s rahul  → ✅ 6,000 tokens
t= 3000s priya  → ✅ 6,000 tokens
```

Priya ne 3 bade sawal me 18,000 tokens kharch kiye; 30s tak sirf 60 tokens refill hue (2,000 + 60 = 2,060 < 6,000), to chautha ruk gaya. Rahul ka bucket alag hai, uska chala. 50 minute baad Priya ka bucket phir bhar gaya. Ek user ki aadat poore app ka bill nahi bigaad sakti. 💰

**Production: Redis wala fixed window** (sab workers/servers ek hi counter dekhein):

```python
import time

import redis                                     # pip install redis; Redis server chahiye (jaise docker se)

r = redis.Redis()


def allow(key: str, limit: int = 60, window: int = 60) -> bool:
    bucket = f"rl:{key}:{int(time.time() // window)}"
    pipe = r.pipeline()
    pipe.incr(bucket)                            # atomic +1
    pipe.expire(bucket, window)                  # purane dabbe khud mit jaayenge
    count, _ = pipe.execute()
    return count <= limit
```

⚠️ redis-py ka API verify karein. Token bucket ko Redis me atomic banane ke liye aksar Lua script use hoti hai (L4 me production patterns).

### 🧪 Khud karo (Mission)

- [ ] **Sliding window counter** implement karo: `estimate = prev_count * (1 - elapsed_in_current / window) + curr_count`. Upar wale 9.0s/10.5s test pe kitni allow hui? FixedWindow aur Log ke beech kahan aaya?
- [ ] `/v1/login` pe **per-IP** limit (5/min, `request.client.host` se) jodo: 6th attempt pe 429. Plus ek username pe 10 galat attempts → 15 minute lock
- [ ] Har response me `X-RateLimit-Limit` aur `X-RateLimit-Remaining` headers jodo (FastAPI `Response` parameter)
- [ ] 🌶️ Token budget ko L2-CH13 ke Claude call se jodo: call se pehle `client.messages.count_tokens(...)` se input estimate + `max_tokens` reserve karo, call ke baad `resp.usage.input_tokens + resp.usage.output_tokens` se actual nikaal ke **bacha hua wapas bucket me** daalo

> 💡 **Pro tip:** Limits ko **config** me rakho (plan → limit), code me hard-code nahi. Aur limit lagne pe user ko dost jaisa message do: "Aaj ka free quota khatam, kal subah 6 baje reset hoga 🌅", na ki bas "429". UX bhi security ka hissa hai.

✅ **Day 4 done?** → `python tracker/progress.py log L2-CH15 4 "fixed/sliding/token bucket + LLM token budget"` 🔥

---

## 📝 Complete Revision Notes

> Gatekeeper ka poora toolkit ek jagah. 🔐

### 1. Key concepts
- **AuthN** = kaun ho (fail → 401). **AuthZ** = kya kar sakte ho (fail → 403).
- **Password storage:** salt (per user, random, secret nahi) + slow KDF (Argon2id > scrypt/bcrypt > PBKDF2 600k+). Plain/encrypted/fast hash ❌.
- **Constant-time compare:** `hmac.compare_digest`, timing attack se bachaav.
- **Pepper:** app-wide secret, DB ke bahar (optional extra layer).
- **Session:** server-side store, turant revoke. **JWT:** self-contained signed claims, stateless, revoke mushkil.
- **JWT = header.payload.signature (base64url).** Encoded, encrypted nahi. Claims: `sub, exp, iat, iss, aud, jti`.
- **HS256** (shared secret) vs **RS256/ES256** (private sign, public verify). Verify me `algorithms` fix.
- **Access token** chhota (5-15 min) + **refresh token** lamba, rotate.
- **OAuth 2.0** = delegated authorization (scoped token). **OIDC** = OAuth + identity (ID token).
- **Auth Code + PKCE:** user wale apps. **Client Credentials:** machine-to-machine. Implicit/Password grant ❌.
- **PKCE:** `challenge = BASE64URL(SHA256(verifier))`; chori hua code bekaar. **`state`:** CSRF se bachaav.
- **API keys:** random, prefix, hash store, ek baar dikhao, scopes, rotate/revoke.
- **CORS:** browser ka rule, auth nahi. Allowlist origins, `*` + credentials ❌.
- **BOLA (OWASP API #1):** har object pe ownership check; 404 return karo.
- **Versioning:** `/v1` prefix; deprecation headers aur sunset date.
- **Rate limiting:** fixed window (boundary burst), sliding log (exact, memory), sliding counter (approx), token bucket (burst + rate + variable cost). 429 + `Retry-After`.
- **Multi-server:** Redis/gateway; memory limiter per-process.
- **LLM:** token budget (`cost = tokens`), `max_tokens` cap, input limit, per-user ₹ cap.

### 2. Syntax cheat-sheet

```python
# Password
salt = os.urandom(16)
dk = hashlib.pbkdf2_hmac("sha256", pw.encode(), salt, 600_000)
hmac.compare_digest(a, b)

# JWT (PyJWT)
token = jwt.encode({"sub": "priya", "exp": now + 900}, SECRET, algorithm="HS256")
payload = jwt.decode(token, SECRET, algorithms=["HS256"])     # algorithms fix!
# errors: jwt.ExpiredSignatureError, jwt.InvalidTokenError

# FastAPI gates
def current_user(creds = Depends(HTTPBearer(auto_error=False))): ...
@v1.get("/admin")  def x(user = Depends(require_role("admin"))): ...
raise HTTPException(429, "too many requests", headers={"Retry-After": "60"})
app.add_middleware(CORSMiddleware, allow_origins=["https://myapp.in"], ...)
v1 = APIRouter(prefix="/v1"); app.include_router(v1)

# Secrets aur keys
secrets.token_urlsafe(32)                        # JWT secret, API key, PKCE verifier
hashlib.sha256(api_key.encode()).hexdigest()     # API key ka stored hash

# Token bucket
tokens = min(capacity, tokens + (now - last) * rate)
allowed = tokens >= cost
```

### 3. Kab kya?

| Situation | Choice |
|---|---|
| Classic server-rendered web app, ek domain | Session cookie (HttpOnly, Secure, SameSite) |
| Mobile app / SPA + API | Short JWT access + refresh token |
| "Login with Google/GitHub" | OIDC, Authorization Code + PKCE |
| Partner ka server tumhari API call kare | API key (scopes) ya OAuth Client Credentials |
| Kai services ek token verify karein | RS256/ES256 + public keys (JWKS) |
| Login brute-force | Per-IP + per-account limit, lockout, MFA |
| LLM endpoint | Per-user token budget + `max_tokens` + daily ₹ cap |
| Kai servers | Redis-based limiter ya API gateway |

### 4. ⚠️ Common galtiyan
1. Passwords plain/sha256 me store karna, ya log me print karna.
2. `==` se hash/signature compare karna.
3. JWT payload me secrets/PII daalna ("encoded = safe" samajhna).
4. Verify me algorithm fix na karna; chhota/hard-coded JWT secret, woh bhi git me.
5. Access token ki lambi expiry (30 din) aur revoke ka koi plan nahi.
6. Login error me batana "ye username exist nahi karta".
7. CORS ko security maan lena; `allow_origins=["*"]` credentials ke saath.
8. Object fetch pe ownership check bhoolna (BOLA).
9. In-memory limiter ke saath 4 workers chalana (4× limit).
10. LLM endpoint pe sirf requests ginna, tokens nahi.

### 5. 🔑 Yaad rakhne wali 5 baatein
1. 401 = kaun ho pata nahi; 403 = pata hai, lekin ijaazat nahi.
2. Password: salt + slow hash + constant-time compare. Khud ka crypto production me nahi.
3. JWT padha ja sakta hai, badla nahi ja sakta (signature). Short expiry, algorithms fix.
4. Har object pe ownership check: login hona authorization nahi hai.
5. Rate limit + token budget = server aur bill dono ki suraksha.

---

## 🧠 Quiz Time

**Q1.** Teen situations me status code kya hoga? (a) Token hi nahi bheja. (b) Priya (role `user`) ne `/admin/stats` khola. (c) Priya ka token 20 minute purana hai (expiry 15 min).
<details><summary>Answer dekho 👀</summary>

(a) **401**, pehchaan hi nahi. (b) **403**, pehchaan liya lekin permission nahi. (c) **401**, token expire hua to pehchaan phir se saabit karni padegi (refresh token ya login).
</details>

**Q2.** Output kya aayega aur kyun?
```python
import hashlib, os
pw = b"chai@123"
a = hashlib.pbkdf2_hmac("sha256", pw, os.urandom(16), 1000)
b = hashlib.pbkdf2_hmac("sha256", pw, os.urandom(16), 1000)
print(a == b)
```
<details><summary>Answer dekho 👀</summary>

**`False`** (lagbhag hamesha). Salt har baar alag random hai, to same password ka hash bhi alag. Isliye salt ko hash ke saath store karte hain, warna verify kaise karoge?
</details>

**Q3.** JWT payload me in me se kya **nahi** daalna chahiye: `sub`, `role`, `exp`, `password_hash`, `aadhaar_number`?
<details><summary>Answer dekho 👀</summary>

`password_hash` aur `aadhaar_number`. JWT ka payload sirf base64url encoded hai: token jiske paas bhi hai (browser extension, logs, proxy), woh padh sakta hai. Sirf zaroori, non-sensitive claims rakho.
</details>

**Q4.** `TokenBucket(capacity=10, rate=1)`. User ne t=0 pe 10 requests bheji (sab allowed). Phir t=3 pe 5 requests ek saath. Kitni allow hongi?
<details><summary>Answer dekho 👀</summary>

**3.** t=0 pe bucket khaali (0). 3 second me 3 × 1 = 3 tokens refill. 5 me se 3 ✅, 2 ❌.
</details>

**Q5.** Fixed window limiter "100 requests per minute" hai. Kisi chalaak user ko 2 second ke andar zyada se zyada kitni requests mil sakti hain?
<details><summary>Answer dekho 👀</summary>

**200.** Minute ke aakhri second me 100, aur agle minute ke pehle second me 100: dono alag windows. Sliding window ya token bucket ye boundary burst rokte hain.
</details>

**Q6.** Tumne `allow_origins=["https://chaikart.in"]` laga diya. Dost bola "ab koi hacker hamari API call nahi kar sakta." Sahi?
<details><summary>Answer dekho 👀</summary>

**Galat.** CORS sirf **browser** ka rule hai: doosri website ka JavaScript tumhare users ke browser se API call na kar sake. Hacker curl, Postman ya Python script se seedha call kar sakta hai. Asli taala: authentication (JWT/API key), authorization, rate limiting.
</details>

**Q7.** Tum ek mobile app me "Login with Google" laga rahe ho. Kaunsa OAuth flow? Aur client secret app ke code me rakhoge?
<details><summary>Answer dekho 👀</summary>

**Authorization Code + PKCE** (OIDC ke saath). Client secret app me **nahi**: mobile app ek "public client" hai, APK se koi bhi secret nikaal sakta hai. PKCE isi liye bana: har login pe naya random verifier, jo secret ka kaam karta hai bina kahin store hue.
</details>

**Q8.** Ek purani library token ke header me likha `alg` padh ke usi algorithm se verify karti thi. Attacker ne header me `"alg": "none"` likh ke signature hata diya. Kya hoga, aur bachaav?
<details><summary>Answer dekho 👀</summary>

Library bina signature ke token maan legi, aur attacker koi bhi payload (role `admin`!) bana lega. Bachaav: verify karte waqt server khud bataye kaunsa algorithm allowed hai (`algorithms=["HS256"]`), token ke header pe kabhi bharosa nahi. Modern PyJWT me `algorithms` dena zaroori hai.
</details>

---

## 👾 Boss Fight: "Gatekeeper: FAQ Brain ko taala lagao" 🔐🧠

**Mission:** L2-CH14 ke ChaiKart FAQ Brain ko ek **secure, multi-user API** banao: login, roles, API keys, har user ki private FAQ collection, rate limits aur Claude ke liye per-user token budget. Sab kuch **tests** se saabit.

**Steps:**
1. Structure:
   ```
   projects/ch15-gatekeeper/
   ├── README.md               # threat model table + endpoints table + kaise run/test karein
   ├── app/
   │   ├── main.py             # FastAPI app, /v1 router, CORS
   │   ├── auth.py             # hash/verify, JWT create/verify, current_user, require_role
   │   ├── keys.py             # API keys: create (sirf hash store), verify, revoke
   │   ├── ratelimit.py        # TokenBucket + per-IP login limiter
   │   └── db.py               # SQLite: users, api_keys, collections, faqs, usage
   ├── tests/test_security.py  # pytest + TestClient
   └── .env.example            # JWT_SECRET=, ANTHROPIC_API_KEY= (asli .env git me nahi!)
   ```
2. CH14 ka search code (`search.py` + index) import karo; startup pe load.
3. Users SQLite me (salted slow hash). `/v1/register`, `/v1/login` → access (15 min) + refresh token.
4. `/v1/search` do tareeke se chale: JWT (logged-in user) **ya** `X-API-Key` (website ka FAQ widget).
5. Har user apni **private FAQ collection** bana sake: `POST /v1/collections`, `POST /v1/collections/{id}/faqs`, `GET /v1/collections/{id}/search`. Doosre user ki collection → **404** (BOLA-safe).
6. Rate limits: `/v1/login` per-IP 5/min; `/v1/search` per user/key token bucket; `/v1/answer` (CH14 ka mini-RAG, Claude) pe per-user **daily token budget**, `usage` table me actual tokens (`resp.usage`) likho.
7. Admin: `/v1/admin/stats` (users, aaj ki requests, aaj ke tokens) + API key create/revoke.
8. README me **threat model** table: khatra → bachaav (brute force → per-IP limit; DB leak → slow hash; token chori → 15 min expiry; BOLA → ownership check; bill shock → token budget...).

**Done ki pehchaan (acceptance criteria):**
- [ ] DB dump me koi plain password ya plain API key nahi
- [ ] JWT secret env var se (32+ bytes), `algorithms` fixed; expired/tampered token → 401 (test se)
- [ ] 401 vs 403 vs 404 sahi jagah, har ek ka test
- [ ] BOLA test: Rahul, Priya ki collection nahi padh/badal sakta
- [ ] Login brute-force aur search flood pe 429 + `Retry-After` (test se)
- [ ] `/v1/answer` pe budget khatam → 429 with friendly Hinglish message
- [ ] CORS sirf apne frontend origin ke liye
- [ ] `pytest` green, kam se kam **10 security tests**

**🌶️ Bonus:** "Login with GitHub" lagao (OAuth Authorization Code flow; GitHub pe OAuth App register karna padega, GitHub docs verify karein). 🌶️🌶️ Redis-based limiter banao aur `uvicorn --workers 2` chala ke saabit karo ki limit dono workers me shared hai.

> Commit karo: `git add projects/ch15-gatekeeper && git commit -m "Boss fight: Gatekeeper secure multi-user FAQ API" && git push`

> 🌟 **Signature Project unlock:** Ye **📄 Chat With Your Documents (#2) v3** ka "multi-user" hissa hai (login, har user ke apne docs, BOLA-safe) aur **🎧 AI Customer Support Agent (#5)** ka secure public API (widget ke liye API key, rate limits, Claude token budget). Jab bhi koi project internet pe jaaye, ye gate saath jaayega! [Signature Projects](../projects/SIGNATURE_PROJECTS.md)

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| Authentication vs authorization? | AuthN = identity verify (password, OTP, OIDC), fail → 401. AuthZ = permission check (roles, ownership, scopes), fail → 403 (ya leak rokne ke liye 404). |
| Passwords kaise store karoge? | Kabhi plain/encrypted/fast hash nahi. Per-user random salt + slow KDF (Argon2id; ya bcrypt/scrypt/PBKDF2 with high cost), parameters hash ke saath store, constant-time compare, rehash on login jab cost badhe. Optional pepper. |
| JWT vs session? JWT revoke kaise karoge? | Session: server store, easy revoke, shared store chahiye. JWT: stateless, scale aasaan, revoke mushkil. JWT revoke: short access expiry + refresh token rotation + `jti` denylist (Redis) ya token version per user. |
| OAuth 2.0 aur OIDC me fark? PKCE kyun? | OAuth = delegated authorization (scoped access token). OIDC = OAuth ke upar identity layer (ID token JWT). PKCE: public clients (mobile/SPA) me intercept hua authorization code bina verifier ke bekaar. |
| API key vs OAuth token? | API key: simple, long-lived, machine/project identity, scopes aur rotation khud manage. OAuth token: short-lived, user ki taraf se delegated, scopes, standard flows. User data ke liye OAuth; server-to-server simple integrations ke liye API key ya Client Credentials. |
| Rate limiting algorithms samjhao. | Fixed window (simple, boundary burst), sliding log (exact, memory heavy), sliding counter (approx, sasta), token bucket (burst + steady rate, variable cost), leaky bucket (smooth). 429 + Retry-After. Distributed: Redis atomic ops/Lua ya gateway. |
| CORS kya hai, kya protect karta hai? | Browser ka same-origin policy relaxation: server batata hai kaunse origins JS se call kar sakte hain (preflight OPTIONS). Sirf browser users ko malicious sites se bachata hai; server-to-server calls pe lagu nahi; auth ka replacement nahi. |
| BOLA kya hai? | Broken Object Level Authorization (OWASP API Top 10 #1): authenticated user object ID badal ke doosre ka data access kare. Fix: har query me ownership/tenant filter, centralized authz checks, tests. |
| **System design:** LLM API ke liye distributed rate limiter, 3 regions, plans (free/pro). | Key = user/API key + plan. Two limits: RPM (token bucket) + tokens/min aur daily token budget (`cost = estimated tokens`, response ke baad actual se reconcile). State Redis me (Lua script for atomic refill+consume), region-local counters + async sync ya global Redis (latency vs accuracy trade-off). Gateway pe pehla check, app me budget check. Headers: limit/remaining/reset; 429 + Retry-After. Fail-open vs fail-closed decision jab Redis down ho. Monitoring: 429 rate per plan, top consumers. |

---

## 🌍 Real Duniya me

- **"Login with Google/GitHub/Apple":** OIDC + Authorization Code + PKCE. Zyada-tar startups auth khud nahi banate; Auth0, Clerk, Firebase Auth, Supabase Auth, Cognito jaise providers use karte hain. 🔑
- **Banking/UPI apps:** short sessions, device binding, OTP/biometric (MFA), har transaction pe dobara verify. Security aur UX ka balance.
- **API keys with prefixes:** Stripe `sk_live_`/`sk_test_` jaise prefixes, Anthropic keys `sk-ant-...` se shuru hoti hain. GitHub secret scanning aise patterns pakad ke leak hui keys ke baare me providers ko alert karta hai. Key leak = turant rotate! 🚨
- **LLM providers ke limits:** Anthropic/OpenAI requests per minute aur tokens per minute limit lagate hain aur 429 dete hain; tumhara app apne users pe apne limits lagata hai.
- **API gateways / CDN:** Nginx, Kong, AWS API Gateway, Cloudflare: rate limiting, API keys, IP blocking app tak pahunchne se pehle hi.
- **BOLA in the wild:** bahut saare data leaks me "URL me ID badli aur doosre ka data mil gaya" hi kahani hoti hai. Isliye OWASP ne ise #1 rakha. 😱

---

## 📚 Free Resources

- **OWASP Password Storage Cheat Sheet:** https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html
- **OWASP Authentication Cheat Sheet:** https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html
- **OWASP API Security Top 10 (2023):** search karein "OWASP API Security Top 10 2023"
- **FastAPI Security tutorial** (OAuth2, JWT, dependencies): https://fastapi.tiangolo.com/tutorial/security/
- **PyJWT docs:** https://pyjwt.readthedocs.io/
- **RFC 7519 (JWT):** https://datatracker.ietf.org/doc/html/rfc7519
- **RFC 7636 (PKCE):** https://datatracker.ietf.org/doc/html/rfc7636
- **"OAuth 2.0 Simplified"** (Aaron Parecki; free online book/site), search karein
- **MDN: CORS guide**, search karein "MDN CORS"
- **Anthropic docs: Rate limits** (Claude API ke limits aur headers), search karein "Claude API rate limits"

---

## ✅ Chapter Checklist

- [ ] AuthN vs AuthZ, 401 vs 403
- [ ] Salt + PBKDF2 hash/verify, constant-time compare, slow hash kyun
- [ ] Sessions vs tokens ka trade-off
- [ ] JWT from scratch: banaya, tamper kiya, expire dekha
- [ ] OAuth 2.0 roles, Auth Code + PKCE flow, OIDC, Client Credentials
- [ ] FastAPI: register, login, `current_user`, `require_role`, API keys, `/v1`
- [ ] CORS preflight samjha (aur ye auth nahi hai)
- [ ] BOLA bug pakda aur fix kiya
- [ ] Fixed window, sliding log, token bucket implement aur compare kiye
- [ ] LLM per-user token budget
- [ ] Boss Fight: Gatekeeper GitHub pe, 10+ security tests ke saath

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  🔐 GATEKEEPER  UNLOCKED!  🎉
   +180 XP  ·  Chapter L2-CH15 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L2-CH15
git add . && git commit -m "Complete L2-CH15: Backend Security: Auth JWT Rate Limiting" && git push
```

## ⏭️ Agle Chapter me...

Tumhare paas ab search engine (CH14) bhi hai, secure API (CH15) bhi, aur Claude se baat karna (CH13) bhi. Ab teeno ko jodne ka waqt! 🧩 Agle chapter me **Level 2 ka Boss Project**: ek **PDF Q&A Bot**. PDF upload karo, woh text nikaalega, chunks me todega, embeddings banayega, aur tumhare sawal ka jawab **page number ke citations** ke saath dega. Yahi hai **RAG**, aur ye tumhare **📄 Chat With Your Documents v1** ka janam hai! 📄🤖

👉 [L2-CH16: Boss Project: PDF Q&A Bot (Simple RAG)](ch16-boss-pdf-qa-bot-simple-rag.md)
