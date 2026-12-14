# ⚡ L1-CH14: DSA 1: Big-O Arrays Hashmaps

> ⏱️ **Time:** 4 din (2 ghante/din) · 🏅 **Badge:** ⚡ Hashmap Hero · ⭐ **XP:** 4 × 20 + 100 = 180
> 🎯 **Is chapter ke baad tum kar paoge:** Kisi bhi code ki speed Big-O me naap sakoge, arrays/strings/hashmaps/prefix sum wale LeetCode Easy-Medium problems (Two Sum, Group Anagrams, Top K Frequent, Product Except Self) khud solve kar sakoge, aur interview me "brute force → optimal" wali baat-cheet kar sakoge.
> 📌 **Pehle ye aana chahiye:** [L1-CH03: Collections: list tuple set dict](ch03-collections-list-tuple-set-dict.md), [L1-CH04: Functions aur Modules](ch04-functions-aur-modules.md), [L1-CH07: Pro Python Setup](ch07-pro-python-setup.md) (pytest)

---

## 🎬 Kahani: Shaadi ka gate aur 2000 mehmaan 💒

Tumhare cousin ki shaadi hai. Gate pe tumhari duty lagi hai: har aane wale ka naam check karo ki wo guest list me hai ya nahi. List me **2000 naam** hain, ek lambe kaagaz pe, bina kisi order ke. 📜

Pehla mehmaan aaya: "Sharma ji." Tum upar se neeche naam padhne lage... 1, 2, 3... 1487 pe mila. 😮‍💨 Peeche 50 log line me khade hain, aunty log gussa ho rahi hain.

Tumhara smart dost Rohan aata hai. Wo list ko **A se Z alphabet wale 26 register** me baant deta hai. Ab "Sharma" aaya → seedha "S" wala register kholo → 80 naam me se mil gaya. ⚡

Phir Rohan ek aur jugaad karta hai: har naam ka ek **locker number** formula se nikaalta hai, jaise library me kitaab ka shelf number. Ab naam bolo, formula lagao, seedha us locker me dekho. **Ek hi step!** 🔐

| Tarika | 2000 guests ke liye steps (worst case) |
|---|---|
| Poori list padho | 2000 |
| Alphabet register | ~80 |
| Locker formula (hashing) | ~1 |

Yahi hai **DSA (Data Structures & Algorithms)**: data ko **kaise rakhein** (structure) aur **kaise dhundhein/process karein** (algorithm), taaki kaam tez ho. Aur pichle chapter wala sawal yaad hai? 10 crore words pe `list` me search vs `dict` me lookup: ek 3 ghante, doosra pal bhar me. 🤯

Google, Microsoft, Amazon, Walmart Labs, Flipkart, har MNC/GCC interview ka **pehla filter** DSA hota hai. Is chapter me hum speed naapna (Big-O) seekhenge aur sabse zyada poochhe jaane wale hathiyaar, **hashmap**, ko master karenge.

---

## 📅 Day 1: Big-O: code ki speed ka "speedometer" ⏱️

### 📖 Samjho

**Algorithm** = kisi problem ko solve karne ke steps ki recipe. 🍳

Do recipes dono sahi answer de sakti hain, lekin ek 1 second me aur doosri 1 ghante me. Kaise compare karein? Seconds me nahi, kyunki tumhara laptop aur mera laptop alag speed ke hain.

Isliye hum poochte hain: **"Input (n) badhega to steps kitne badhenge?"** Isi ko **Big-O notation** kehte hain (time complexity, yaani "kitna time lagega" ka formula).

| Big-O | Naam | Matlab | Real life | n = 1000 pe steps |
|---|---|---|---|---|
| **O(1)** | Constant | n kuch bhi ho, utne hi steps | Locker number se seedha kholna | 1 |
| **O(log n)** | Logarithmic | Har step pe problem aadhi | Dictionary me word dhundhna (beech se kholo) | ~10 |
| **O(n)** | Linear | Har item ek baar dekho | Guest list upar se neeche padhna | 1,000 |
| **O(n log n)** | Linearithmic | Achhi sorting | Cards ko smartly sort karna | ~10,000 |
| **O(n²)** | Quadratic | Har item ko har item se milao | Class me har student har student se haath milaye | 1,000,000 |
| **O(2ⁿ)** | Exponential | Har item pe "lo ya chhodo" | Saare possible combinations try karna | Universe khatam ho jayega 💀 |

**Big-O ke 3 rules:**
1. **Worst case dekho.** Guest list me Sharma ji aakhri naam bhi ho sakte hain.
2. **Constants hatao.** `2n + 5` steps = O(n). `3n²` = O(n²). Hum sirf "growth ka shape" dekhte hain.
3. **Sabse bada term rakho.** `n² + n + 100` = O(n²), kyunki n bada hote hi n² sab pe bhari padta hai.

**Code se Big-O kaise padhein:**
- Ek loop jo n baar chale → O(n)
- Loop ke andar loop (dono n) → O(n²)
- Har step pe n aadha (`n //= 2`) → O(log n)
- Do alag loops ek ke baad ek → O(n) + O(n) = O(n) (guna nahi, jod!)

**Space complexity** = extra memory kitni lagi. Naya list banaya jiska size n hai → O(n) space. Sirf 2-3 variables → O(1) space.

### 💻 Code karo

Pehle steps gin ke dekhte hain (ye har laptop pe same aayega):

```python
def linear_search_steps(arr, target):
    steps = 0
    for x in arr:
        steps += 1
        if x == target:
            break
    return steps

def handshake_steps(n):
    steps = 0
    for i in range(n):
        for j in range(n):
            steps += 1
    return steps

def halving_steps(n):
    steps = 0
    while n > 1:
        n //= 2      # har baar aadha
        steps += 1
    return steps

for n in [10, 100, 1000]:
    arr = list(range(n))
    print(f"n={n:>5} | O(log n)={halving_steps(n):>3} | O(n)={linear_search_steps(arr, -1):>5} | O(n^2)={handshake_steps(n):>8}")
```

**Output:**
```
n=   10 | O(log n)=  3 | O(n)=   10 | O(n^2)=     100
n=  100 | O(log n)=  6 | O(n)=  100 | O(n^2)=   10000
n= 1000 | O(log n)=  9 | O(n)= 1000 | O(n^2)= 1000000
```

Dekha? n 100 guna badha (10 → 1000), to O(n²) **10,000 guna** badh gaya, jabki O(log n) sirf 3 se 9 hua. 😎

Ab asli stopwatch se `list` vs `set` me search naapte hain:

```python
import timeit

n = 1_000_000
data_list = list(range(n))
data_set = set(data_list)
target = n - 1   # worst case: aakhri item

t_list = timeit.timeit(lambda: target in data_list, number=100)
t_set = timeit.timeit(lambda: target in data_set, number=100)

print(f"list me 100 searches: {t_list:.4f} sec")
print(f"set  me 100 searches: {t_set:.6f} sec")
print(f"set lagbhag {t_list / t_set:,.0f}x tez!")
```

**Output (example, tumhare numbers alag honge):**
```
list me 100 searches: 0.9812 sec
set  me 100 searches: 0.000004 sec
set lagbhag 245,300x tez!
```

`list` me `in` = O(n) (har item check). `set` me `in` = O(1) (seedha locker). Yahi Rohan ka jugaad hai! 🔐

### 🧪 Khud karo (Mission)

- [ ] In teeno ka Big-O batao: (a) list ka max nikalna, (b) list ka pehla element, (c) har pair ka sum print karna
- [ ] `timeit` se `n = 10_000, 100_000, 1_000_000` pe list search ka time naapo. Kya time ~10x-10x badhta hai? (O(n) ka saboot)
- [ ] `halving_steps(1_000_000_000)` chalao. 1 arab ke liye sirf kitne steps? 🤯
- [ ] 🌶️ Ye function O(?) hai? `for i in range(n): for j in range(i, n): ...` (Hint: total steps `n(n+1)/2` hain. Constants hata do.)

> 💡 **Pro tip:** Interview me code likhne ke baad bina pooche bolo: "Ye O(n) time aur O(n) space hai." Interviewer ko ye aadat bahut pasand aati hai. ✅

✅ **Day 1 done?** → `python tracker/progress.py log L1-CH14 1 "Big-O, timing experiments"` 🔥

---

## 📅 Day 2: Arrays aur Strings: line me khade dabbe 📦📦📦

### 📖 Samjho

**Array** = memory me ek ke baad ek rakhe hue dabbe, jaise train ke coaches ki numbering. Python ka `list` andar se **dynamic array** hai (zaroorat padne pe khud bada ho jata hai).

Index pata ho to seedha us dabbe pe jao: `arr[5]` = O(1). Lekin beech me kuch daalna ya nikaalna mehnga hai, kyunki baaki sabko khisakna padta hai (jaise cinema row me beech me ek seat chahiye ho to sabko uthna padta hai 🎬).

| Operation | Example | Big-O | Kyun |
|---|---|---|---|
| Index se padhna | `arr[i]` | O(1) | Seedha address pata hai |
| Aakhir me jodna | `arr.append(x)` | O(1)* | Aakhir me jagah hai |
| Aakhir se nikaalna | `arr.pop()` | O(1) | Kisi ko khisakna nahi |
| Shuru/beech me daalna | `arr.insert(0, x)` | O(n) | Sabko ek kadam peeche |
| Shuru se nikaalna | `arr.pop(0)` | O(n) | Sabko ek kadam aage |
| Search | `x in arr` | O(n) | Har dabba kholo |
| Slice | `arr[a:b]` | O(b−a) | Naya list banta hai |
| Sort | `arr.sort()` | O(n log n) | Timsort |

\* **Amortized O(1)** = kabhi-kabhi list full hone pe Python badi jagah leke sab copy karta hai (mehnga), lekin average me O(1) hi padta hai.

**Strings** bhi characters ka array hain, lekin **immutable** (badal nahi sakte). Isliye loop me `s += ch` har baar naya string banata hai. Bahut saare tukde jodne ho to list me daalo aur end me `"".join(parts)` karo. ✅

**Prefix Sum** 🧮: ek baar "running total" bana lo, phir kisi bhi range ka sum O(1) me.

```
nums   = [3, 1, 4, 1, 5]
prefix = [0, 3, 4, 8, 9, 14]      # prefix[i] = pehle i numbers ka sum
sum(nums[1..3]) = prefix[4] - prefix[1] = 9 - 3 = 6   (1 + 4 + 1) ✅
```

Analogy: Paytm passbook me har din ka "closing balance" likha hai. Kisi bhi do dates ke beech kitna kharcha hua? Bas do balance ka difference! 💸

### 💻 Code karo

Teen LeetCode problems, har ek brute force se optimal tak:

```python
from collections import Counter

# LeetCode #1480: Running Sum of 1d Array (prefix sum ka basic)
def running_sum(nums):
    result, total = [], 0
    for x in nums:
        total += x
        result.append(total)
    return result

# Range sum O(1) me, prefix array ki madad se
def build_prefix(nums):
    prefix = [0]
    for x in nums:
        prefix.append(prefix[-1] + x)
    return prefix

def range_sum(prefix, left, right):   # nums[left..right] dono shamil
    return prefix[right + 1] - prefix[left]

# LeetCode #268: Missing Number (0..n me se ek gayab)
def missing_number(nums):
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)   # Gauss ka formula: O(n) time, O(1) space

# LeetCode #169: Majority Element (n/2 se zyada baar aane wala)
def majority_counter(nums):
    return Counter(nums).most_common(1)[0][0]      # O(n) time, O(n) space

def majority_boyer_moore(nums):                    # O(n) time, O(1) space 😎
    candidate, count = None, 0
    for x in nums:
        if count == 0:
            candidate = x
        count += 1 if x == candidate else -1
    return candidate

print(running_sum([1, 2, 3, 4]))
p = build_prefix([3, 1, 4, 1, 5])
print(p, "-> sum(1..3) =", range_sum(p, 1, 3))
print(missing_number([3, 0, 1]))
print(missing_number([9, 6, 4, 2, 3, 5, 7, 0, 1]))
print(majority_counter([2, 2, 1, 1, 1, 2, 2]), majority_boyer_moore([2, 2, 1, 1, 1, 2, 2]))
```

**Output:**
```
[1, 3, 6, 10]
[0, 3, 4, 8, 9, 14] -> sum(1..3) = 6
2
8
2 2
```

**Boyer-Moore voting** ko aise samjho: chunav me har "majority" vote kisi "doosre" vote ko cancel karta hai. Jo n/2 se zyada hai, wo cancel hone ke baad bhi bacha rahega. 🗳️

### 🐛 Bug dhundho

```python
def build_sentence(words):
    s = ""
    for w in words:
        s = s + w + " "
    return s
```

Galat answer to nahi deta, lekin 1 lakh words pe bahut slow hai aur aakhir me ek extra space bhi chhodta hai. Kyun? Har `+` naya string banata hai → total O(n²) copying. Fix: `return " ".join(words)` → O(n) aur extra space bhi nahi. ✅

### 🧪 Khud karo (Mission)

- [ ] `itertools.accumulate([1, 2, 3, 4])` chala ke dekho. `running_sum` jaisa hi result? `list()` me wrap karna padega.
- [ ] `missing_number` ka XOR version likho (Hint: `a ^ a = 0`, `a ^ 0 = a`; 0..n aur nums sab ko XOR karo)
- [ ] Ek list ki **rotation**: `[1,2,3,4,5]` ko k=2 right rotate → `[4,5,1,2,3]`. Slicing se 1 line me karo.
- [ ] 🌶️ 30 din ke daily steps (walking) ki list lo. Prefix sum banao aur 5 queries ka answer O(1) me do: "din 5 se 12 tak total kitne steps?"

> 💡 **Fun fact:** Python ka `sort()` **Timsort** algorithm use karta hai, jo Tim Peters ne 2002 me Python ke liye banaya tha. Baad me Java ne bhi objects sort karne ke liye ise apna liya! 🐍☕

✅ **Day 2 done?** → `python tracker/progress.py log L1-CH14 2 "arrays, strings, prefix sum, majority"` 🔥

---

## 📅 Day 3: Hashmap ka jaadu: O(1) lookup 🔐

### 📖 Samjho

**Hashmap** (Python me `dict`) = key → value ka store, jahan key se value **lagbhag O(1)** me milti hai.

**Andar kya hota hai?** (Rohan ka locker system 🔐)
1. Key (jaise `"Sharma"`) ko ek **hash function** me daalo → ek bada number milta hai: `hash("Sharma")`.
2. Us number se locker number nikaalo: `hash % lockers_ki_ginti`.
3. Us locker me value rakh do. Dhundhte waqt bhi yahi formula → seedha wahi locker. ⚡

Kabhi do keys ka locker same aa jaye to use **collision** kehte hain. Python ise smartly handle karta hai (doosra khaali locker dhundh leta hai). Isliye average O(1), worst case O(n) (bahut rare).

**Set** = sirf keys wala hashmap (value nahi). "Ye cheez dekhi hai ya nahi?" ka best jawab. ✅

| Operation | `dict` | `set` |
|---|---|---|
| Add | `d[k] = v` O(1) | `s.add(x)` O(1) |
| Lookup | `d[k]` / `d.get(k, default)` O(1) | `x in s` O(1) |
| Delete | `del d[k]` O(1) | `s.remove(x)` O(1) |
| Key ki shart | Hashable (immutable): `int`, `str`, `tuple` | Same |

⚠️ `list` key nahi ban sakti (`TypeError: unhashable type: 'list'`), kyunki list badal sakti hai aur badalne pe locker number badal jayega! Tuple chalega. ✅

**Interview ke 3 golden hashmap patterns:**

| Pattern | Kab use karo | Example |
|---|---|---|
| **"Seen" set** | Duplicate / "pehle dekha?" | Contains Duplicate |
| **Complement lookup** | "Do numbers jinka sum target ho" | Two Sum |
| **Counting / grouping** | Frequency gino ya same "signature" wale ek saath | Anagram, Group Anagrams, Top K |

Do helper jo zindagi aasan karte hain:
- `Counter(iterable)` → har cheez ki ginti (`collections` module se)
- `defaultdict(list)` → nayi key pe khud khaali list bana deta hai

### 💻 Code karo

```python
from collections import Counter, defaultdict

# LeetCode #217: Contains Duplicate ("seen" set)
def contains_duplicate(nums):
    seen = set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False

# LeetCode #1: Two Sum (complement lookup) ⭐ sabse famous
def two_sum(nums, target):
    index_of = {}                       # number -> uska index
    for i, x in enumerate(nums):
        need = target - x               # mujhe kaunsa saathi chahiye?
        if need in index_of:            # O(1) check
            return [index_of[need], i]
        index_of[x] = i
    return []

# LeetCode #242: Valid Anagram (counting)
def is_anagram(s, t):
    return Counter(s) == Counter(t)

# LeetCode #49: Group Anagrams (grouping by signature)
def group_anagrams(words):
    groups = defaultdict(list)
    for w in words:
        key = tuple(sorted(w))          # "eat" -> ('a','e','t')
        groups[key].append(w)
    return list(groups.values())

print(contains_duplicate([1, 2, 3, 1]), contains_duplicate([1, 2, 3, 4]))
print(two_sum([2, 7, 11, 15], 9))
print(two_sum([3, 2, 4], 6))
print(is_anagram("listen", "silent"), is_anagram("rat", "car"))
print(group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"]))
```

**Output:**
```
True False
[0, 1]
[1, 2]
True False
[['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
```

**Two Sum ko dimaag me chalao** (`[2, 7, 11, 15]`, target 9):

| i | x | need = 9 − x | `index_of` me hai? | `index_of` ab |
|---|---|---|---|---|
| 0 | 2 | 7 | ❌ | {2: 0} |
| 1 | 7 | 2 | ✅ index 0 | → return [0, 1] 🎉 |

Brute force (har pair check) = O(n²). Hashmap wala = **O(n)** time, O(n) space. Ek extra dict ke badle 1000x speed! Isko kehte hain **space-time tradeoff**. ⚖️

### 🧪 Khud karo (Mission)

- [ ] Two Sum ka brute force version (do loops) likho aur 10,000 numbers pe dono ka time compare karo
- [ ] `is_anagram` bina `Counter` ke likho: ek dict se ginti badhao (s ke liye) aur ghatao (t ke liye)
- [ ] **First unique character** (LeetCode #387): `"leetcode"` me pehla character jo sirf ek baar aaye uska index do (answer `0`)
- [ ] 🌶️ Group Anagrams me `sorted` ki jagah 26 size ka count tuple key banao. Big-O kya hua? (O(n·k log k) → O(n·k))

> 💡 **Pro tip:** Jab bhi interview me tumhara pehla idea "do nested loops" ho, khud se poochho: **"Kya hashmap se inner loop hata sakta hoon?"** 70% baar jawab haan hota hai. 🔑

✅ **Day 3 done?** → `python tracker/progress.py log L1-CH14 3 "hashmap, two sum, anagrams"` 🔥

---

## 📅 Day 4: Top K, Product Except Self aur Prefix Sum + Hashmap combo 🧠

### 📖 Samjho

Aaj teen "Medium" problems, jo MNC interviews me baar-baar aate hain.

**1. Top K Frequent Elements (#347):** sabse zyada aane wale k numbers.
- Tarika A: `Counter(nums).most_common(k)` → andar heap/sort, O(n log k) ya O(n log n)
- Tarika B: **Bucket sort** → index = frequency. Frequency max n ho sakti hai, to n+1 buckets banao aur ulta chalo. **O(n)** 🚀

**2. Product of Array Except Self (#238):** har index pe baaki sab ka product, **division ke bina**.
- Trick: `answer[i] = (i ke left sab ka product) × (i ke right sab ka product)`
- Do pass: left se prefix product, right se suffix product. O(n) time.

```
nums   =  [1,  2,  3,  4]
left   =  [1,  1,  2,  6]    # i se pehle wale sabka product
right  =  [24, 12, 4,  1]    # i ke baad wale sabka product
answer =  [24, 12, 8,  6]    # left × right
```

**3. Subarray Sum Equals K (#560):** kitne continuous tukdon ka sum exactly k hai? Ye **Prefix Sum + Hashmap** combo hai, interview ka favourite! ⭐
- Idea: agar abhi tak ka sum `s` hai aur pehle kabhi sum `s − k` tha, to beech wala tukda ka sum k hai.
- Hashmap me rakho: "kaunsa prefix sum kitni baar aaya."

**Problem solve karne ka framework (UMPIRE)** 🧭:

| Step | Kya karna hai |
|---|---|
| **U**nderstand | Sawal apne shabdon me bolo, 2 examples haath se chalao, edge cases poochho (khaali list? negative numbers? duplicates?) |
| **M**atch | Kaunsa pattern? Seen-set, complement, counting, prefix sum... |
| **P**lan | Pehle brute force bolo + uska Big-O. Phir optimize karo. |
| **I**mplement | Saaf code, achhe variable names |
| **R**eview | Ek example haath se code me chalao (dry run) |
| **E**valuate | Time/space complexity batao, aur kya behtar ho sakta hai |

### 💻 Code karo

```python
from collections import Counter

# LeetCode #347: Top K Frequent Elements (bucket sort, O(n))
def top_k_frequent(nums, k):
    count = Counter(nums)
    buckets = [[] for _ in range(len(nums) + 1)]   # index = frequency
    for num, freq in count.items():
        buckets[freq].append(num)
    result = []
    for freq in range(len(buckets) - 1, 0, -1):    # zyada frequency se shuru
        for num in buckets[freq]:
            result.append(num)
            if len(result) == k:
                return result
    return result

# LeetCode #238: Product of Array Except Self (prefix x suffix)
def product_except_self(nums):
    n = len(nums)
    answer = [1] * n
    left = 1
    for i in range(n):              # left pass
        answer[i] = left
        left *= nums[i]
    right = 1
    for i in range(n - 1, -1, -1):  # right pass
        answer[i] *= right
        right *= nums[i]
    return answer

# LeetCode #560: Subarray Sum Equals K (prefix sum + hashmap)
def subarray_sum(nums, k):
    count_of_prefix = {0: 1}        # khaali prefix ka sum 0, ek baar
    running, total = 0, 0
    for x in nums:
        running += x
        total += count_of_prefix.get(running - k, 0)
        count_of_prefix[running] = count_of_prefix.get(running, 0) + 1
    return total

print(top_k_frequent([1, 1, 1, 2, 2, 3], 2))
print(top_k_frequent([4, 4, 5, 5, 5, 6], 1))
print(product_except_self([1, 2, 3, 4]))
print(product_except_self([-1, 1, 0, -3, 3]))
print(subarray_sum([1, 1, 1], 2))
print(subarray_sum([1, 2, 3], 3))
```

**Output:**
```
[1, 2]
[5]
[24, 12, 8, 6]
[0, 0, 9, 0, 0]
2
2
```

`subarray_sum([1, 2, 3], 3)` = 2 kyunki `[1, 2]` aur `[3]` dono ka sum 3 hai. ✅

**Tests likhna (pytest):** interview ke baad bhi, asli job me har function ke tests hote hain. `projects/dsa/test_arrays.py`:

```python
from arrays import two_sum, product_except_self

def test_two_sum_basic():
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]

def test_two_sum_no_answer():
    assert two_sum([1, 2], 10) == []

def test_product_with_zero():
    assert product_except_self([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]
```

Chalao: `pytest projects/dsa -q` 🧪

### 🧪 Khud karo (Mission)

- [ ] `top_k_frequent` ko `heapq.nlargest(k, count.keys(), key=count.get)` se 1 line me likho
- [ ] `product_except_self` ka dry run kaagaz pe `[2, 3, 4]` ke liye karo (answer `[12, 8, 6]`)
- [ ] `subarray_sum([3, 4, 7, 2, -3, 1, 4, 2], 7)` ka answer khud socho, phir code se check karo (answer: 4)
- [ ] 🌶️ **Longest Consecutive Sequence (#128):** `[100, 4, 200, 1, 3, 2]` → 4 (1,2,3,4). O(n) me, set ke saath. Hint: sirf un numbers se ginti shuru karo jinka `x-1` set me nahi hai.

> 💡 **Pro tip:** NeetCode ki "Arrays & Hashing" list exactly isi chapter ka syllabus hai. Roz 2 problems karo, 15 din me pattern dimaag me baith jayega. 🧠

✅ **Day 4 done?** → `python tracker/progress.py log L1-CH14 4 "top k, product except self, prefix+hashmap"` 🔥

---

## 📝 Complete Revision Notes

> Interview se ek raat pehle sirf ye section padho. ⚡

### 1. Big-O (time complexity)
- **Definition:** Input size n badhne pe steps kaise badhte hain. Seconds nahi, **growth ka shape**.
- **Rules:** worst case lo, constants hatao (`5n` → O(n)), sabse bada term rakho (`n² + n` → O(n²)).
- **Padhne ka tarika:** ek loop O(n); nested loops O(n²); har step aadha O(log n); alag-alag loops jodte hain, guna nahi.
- **Space complexity:** extra memory. Naya size-n list/dict → O(n); kuch variables → O(1).
- **Order (fast → slow):** O(1) < O(log n) < O(n) < O(n log n) < O(n²) < O(2ⁿ) < O(n!)

### 2. Arrays (Python `list`)
- Dynamic array. `arr[i]`, `append`, `pop()` → O(1). `insert(0, x)`, `pop(0)`, `x in arr` → O(n). `sort` → O(n log n).
- Shuru se baar-baar nikaalna ho to `collections.deque` (`popleft()` O(1)), list nahi.

### 3. Strings
- Immutable. Loop me `s += x` → O(n²) tak ja sakta hai. Fix: list me jodo, end me `"".join(parts)`.
- Common tools: `s[::-1]`, `sorted(s)`, `Counter(s)`, `s.isalnum()`, `s.lower()`.

### 4. Prefix Sum
- `prefix[0] = 0`, `prefix[i+1] = prefix[i] + nums[i]`
- Range sum `nums[l..r] = prefix[r+1] − prefix[l]` → O(1) per query (build O(n)).
- **Prefix + hashmap:** "kitne subarray ka sum k?" → `count[running − k]` jodte jao (#560).

### 5. Hashmap / Set
- Hash function → locker number → average O(1) add/lookup/delete. Collision rare, worst case O(n).
- Keys **hashable** honi chahiye (int, str, tuple). List/dict/set key nahi ban sakte.
- `d.get(k, 0)`, `Counter`, `defaultdict(list)`, `set()` sabse kaam ke tools.

### Cheat-sheet: Pattern → Problem

| Pattern | Pehchaan ("sawal me ye dikhe to...") | Tool | Problems |
|---|---|---|---|
| Seen set | "duplicate hai?", "pehle aaya?" | `set` | #217 |
| Complement | "do numbers ka sum = target" | `dict` value→index | #1 |
| Counting | "same characters?", "frequency" | `Counter` | #242, #169, #347 |
| Grouping by key | "same type wale ek saath" | `defaultdict(list)` | #49 |
| Math trick | "0..n me ek gayab" | Gauss sum / XOR | #268 |
| Prefix sum | "range ka sum baar-baar" | prefix array | #1480 |
| Prefix + hashmap | "kitne subarray ka sum = k" | `dict` sum→count | #560 |
| Prefix × suffix | "baaki sab ka product" | do passes | #238 |
| Bucket sort | "top k frequent" O(n) | list of lists | #347 |
| Voting | "majority, O(1) space" | Boyer-Moore | #169 |

### Complexity table (ek nazar me)

| Problem | Brute force | Optimal |
|---|---|---|
| Two Sum | O(n²) | O(n) time, O(n) space |
| Contains Duplicate | O(n²) | O(n) set (ya O(n log n) sort) |
| Valid Anagram | O(n log n) sort | O(n) count |
| Group Anagrams | — | O(n·k log k) sort-key, O(n·k) count-key |
| Top K Frequent | O(n log n) sort | O(n) bucket |
| Product Except Self | O(n²) | O(n), O(1) extra (output chhod ke) |
| Subarray Sum = K | O(n²) | O(n) |

### ⚠️ Common galtiyan
1. Loop ke andar `x in some_list` lagana → chupke se O(n²). List ko pehle `set` banao.
2. Two Sum me pehle `index_of[x] = i` daal dena, phir check karna → same element do baar use ho jata hai (`[3]`, target 6 → galat `[0, 0]`).
3. List ko dict key banana → `TypeError: unhashable type: 'list'`. `tuple(...)` use karo.
4. Prefix sum me `prefix[0] = 0` bhool jaana → off-by-one errors.
5. #560 me `count_of_prefix = {0: 1}` bhool jaana → shuru se shuru hone wale subarrays miss.
6. Big-O batate waqt `sorted()` ka O(n log n) bhool jaana.
7. Space complexity bataana bhool jaana. Interviewer dono poochta hai.

### 🔑 Yaad rakhne wali 5 baatein
1. Big-O = growth ka shape, worst case, constants nahi.
2. "Nested loop" dikhe → hashmap se ek loop hatao.
3. `set` = "dekha ya nahi", `dict` = "kahan/kitni baar", `Counter` = ginti.
4. Range sum baar-baar → prefix sum. Subarray sum = k → prefix + hashmap.
5. Interview me hamesha: brute force bolo → optimize → code → dry run → complexity.

---

## 🧠 Quiz Time

**Q1.** Iska Big-O kya hai?
```python
for i in range(n):
    print(i)
for j in range(n):
    print(j)
```
<details><summary>Answer dekho 👀</summary>

**O(n).** Do alag loops: n + n = 2n → constant hatao → O(n). Nested hote to O(n²).
</details>

**Q2.** Ye kya print karega?
```python
n, steps = 64, 0
while n > 1:
    n //= 2
    steps += 1
print(steps)
```
<details><summary>Answer dekho 👀</summary>

`6`. 64 → 32 → 16 → 8 → 4 → 2 → 1. Ye O(log n) hai (log₂64 = 6).
</details>

**Q3.** `arr.pop()` aur `arr.pop(0)` me speed ka kya fark hai?
<details><summary>Answer dekho 👀</summary>

`pop()` aakhir se nikaalta hai: O(1). `pop(0)` shuru se nikaalta hai aur baaki sabko khisakata hai: O(n). Queue chahiye to `deque.popleft()` use karo.
</details>

**Q4.** 🐛 Bug dhundho: `two_sum([3, 3], 6)` ka answer `[0, 1]` aana chahiye.
```python
def two_sum(nums, target):
    index_of = {}
    for i, x in enumerate(nums):
        index_of[x] = i
        if target - x in index_of:
            return [index_of[target - x], i]
```
<details><summary>Answer dekho 👀</summary>

Pehle hi `index_of[3] = 0` rakh diya, phir check kiya. `3` ka complement `3` turant mil gaya, aur `[0, 0]` return hua (same element do baar). Fix: **pehle check karo, phir store karo.**
</details>

**Q5.** Ye error kyun deta hai? `d = {}; d[[1, 2]] = "pair"`
<details><summary>Answer dekho 👀</summary>

List **mutable** hai, isliye hashable nahi. Dict key ke liye immutable chahiye: `d[(1, 2)] = "pair"` ✅
</details>

**Q6.** Output kya hoga?
```python
from collections import Counter
print(Counter("banana").most_common(2))
```
<details><summary>Answer dekho 👀</summary>

`[('a', 3), ('n', 2)]`. 'a' 3 baar, 'n' 2 baar, 'b' 1 baar.
</details>

**Q7.** Prefix array `[0, 2, 5, 9, 14]` hai (nums = `[2, 3, 4, 5]`). `nums[1..3]` ka sum kya hai, aur kaise nikala?
<details><summary>Answer dekho 👀</summary>

`prefix[4] − prefix[1] = 14 − 2 = 12` (3 + 4 + 5). O(1) me!
</details>

**Q8.** "Space-time tradeoff" Two Sum me kaise dikhta hai?
<details><summary>Answer dekho 👀</summary>

Extra O(n) memory (dict) lekar time O(n²) se O(n) ho gaya. Zyada memory dekar speed khareedi. ⚖️
</details>

---

## 👾 Boss Fight: "DSA Armory": 10 problems, tests ke saath 🗡️

**Mission:** `projects/dsa/` me apna pehla DSA "hathiyaar ghar" banao: 10 problems ke solutions, har ek ke tests aur Big-O ke saath. Ye folder aage ke saare DSA chapters me badhta jayega. 💪

**Steps:**
1. Folder banao:
   ```
   projects/dsa/
   ├── README.md
   ├── arrays_hashing.py
   └── test_arrays_hashing.py
   ```
2. `arrays_hashing.py` me ye 10 functions likho, har function ke upar docstring me **LeetCode number, pattern, time, space**:
   - #1 Two Sum, #217 Contains Duplicate, #242 Valid Anagram, #49 Group Anagrams, #347 Top K Frequent
   - #169 Majority Element, #268 Missing Number, #1480 Running Sum, #238 Product Except Self, #560 Subarray Sum Equals K
3. Har function ke kam se kam **2 tests** likho: ek normal case, ek edge case (khaali list, ek element, negative numbers, zero).
4. `pytest projects/dsa -q` chalao, sab green karo. ✅
5. `README.md` me table banao: Problem | Pattern | Time | Space | Ek line me trick.
6. Kam se kam 3 problems LeetCode pe bhi submit karo aur "Accepted" ka screenshot README me daalo. 🏆

**Done ki pehchaan (acceptance criteria):**
- [ ] 10 functions, sab docstring ke saath (number + pattern + Big-O)
- [ ] Kam se kam 20 tests, sab pass
- [ ] Koi bhi solution O(n²) nahi hai (Group Anagrams ka sort-key chalega)
- [ ] `ruff check projects/dsa` clean
- [ ] README me complexity table

**🌶️ Bonus:** Ek `benchmark.py` banao jo Two Sum ke brute force aur hashmap version ko n = 1,000 / 5,000 / 10,000 pe time kare aur matplotlib se graph banaye (x = n, y = seconds). O(n²) ka curve upar bhaagta dikhega! 📈

> Project commit karo: `git add projects/dsa && git commit -m "Boss fight: DSA armory (arrays & hashing)" && git push`

---

## 💼 Interview Corner

### Problem table (ratta nahi, pattern yaad karo)

| # | Problem | Level | Pattern | Approach (1 line) | Time / Space |
|---|---|---|---|---|---|
| 1 | Two Sum | Easy | Complement hashmap | `need = target − x`, dict me dekho, phir daalo | O(n) / O(n) |
| 217 | Contains Duplicate | Easy | Seen set | Set me pehle se hai → True | O(n) / O(n) |
| 242 | Valid Anagram | Easy | Counting | `Counter(s) == Counter(t)` | O(n) / O(1)* |
| 49 | Group Anagrams | Medium | Group by key | Key = sorted tuple ya 26-count tuple | O(n·k log k) / O(n·k) |
| 347 | Top K Frequent Elements | Medium | Counting + bucket | Bucket index = frequency, ulta chalo | O(n) / O(n) |
| 169 | Majority Element | Easy | Voting | Boyer-Moore | O(n) / O(1) |
| 268 | Missing Number | Easy | Math | `n(n+1)/2 − sum` ya XOR | O(n) / O(1) |
| 1480 | Running Sum of 1d Array | Easy | Prefix sum | Running total | O(n) / O(n) |
| 238 | Product of Array Except Self | Medium | Prefix × suffix | Left pass, right pass | O(n) / O(1)** |
| 560 | Subarray Sum Equals K | Medium | Prefix + hashmap | `count[running − k]` | O(n) / O(n) |

\* Sirf 26 lowercase letters ho to. \*\* Output array ko count nahi karte.

### Poora solution 1: Two Sum, interview wali baat-cheet ke saath 🎙️

> **Tum:** "Brute force me har pair check karunga: O(n²) time, O(1) space. Lekin har number ke liye mujhe bas ye jaanna hai ki `target − x` pehle aaya ya nahi. Ye 'pehle dekha?' wala sawal hashmap O(1) me deta hai. To ek pass me ho jayega: O(n) time, O(n) space. Theek hai to code karun?"

```python
def two_sum(nums: list[int], target: int) -> list[int]:
    index_of: dict[int, int] = {}
    for i, x in enumerate(nums):
        need = target - x
        if need in index_of:          # pehle check...
            return [index_of[need], i]
        index_of[x] = i               # ...phir store (same element 2 baar na ho)
    return []                         # LeetCode guarantee deta hai answer hai
```

### Poora solution 2: Top K Frequent, heap version (follow-up ke liye)

```python
import heapq
from collections import Counter

def top_k_frequent_heap(nums: list[int], k: int) -> list[int]:
    count = Counter(nums)                                  # O(n)
    return heapq.nlargest(k, count.keys(), key=count.get)  # O(n log k)
```

Follow-up "agar data stream me aa raha ho (poora array memory me na ho)?" → size-k **min-heap** rakho: naya element aaye, push karo, size k se zyada ho to sabse chhota pop karo. 🧠

### Poora solution 3: Longest Consecutive Sequence (#128, bonus Medium)

```python
def longest_consecutive(nums: list[int]) -> int:
    num_set = set(nums)
    best = 0
    for x in num_set:
        if x - 1 not in num_set:          # sirf sequence ki shuruaat se gino
            length = 1
            while x + length in num_set:
                length += 1
            best = max(best, length)
    return best
```

Lagta hai nested loop = O(n²)? Nahi! Har number `while` me **sirf ek baar** aata hai (sirf shuruaat se ginte hain), to total **O(n)**. Ye "amortized analysis" ka classic example hai. 😎

### Conceptual sawal

| Sawal | Short answer |
|---|---|
| Hashmap ka lookup O(1) kaise hai? | Key ka hash → bucket index → seedha wahan. Average O(1); bahut collisions ho to worst O(n). |
| Collision kya hai? | Do alag keys ka same bucket. Python open addressing (doosra slot probe) se handle karta hai. |
| `list.append` O(1) kyun kehte hain jabki kabhi resize hota hai? | Amortized: resize kabhi-kabhi hota hai aur capacity geometric badhti hai, to average O(1). |
| Set vs list kab? | Membership check (`in`) baar-baar → set. Order/duplicates/index chahiye → list. |
| Space-time tradeoff ka example? | Two Sum: O(n) extra memory dekar O(n²) → O(n). Caching bhi yahi hai. |

---

## 🌍 Real Duniya me

- **Tokenizer ka vocabulary:** LLM tokenizer andar se `dict` hai: `"chai" → 12345` (token → ID). Har request me lakhon lookups, sab O(1). Agar list hoti to ChatGPT aaj bhi pehla jawab type kar raha hota. 🐢
- **Caching:** Swiggy/Zomato jaise apps me "ye result pehle nikala tha?" Redis (ek bada distributed hashmap) se O(1) me milta hai. LLM apps me **prompt/semantic cache** bhi isi idea pe hai (Level 4).
- **Deduplication:** RAG pipeline me same document do baar index na ho, iske liye content ka hash `set` me rakhte hain (Level 3).
- **Prefix sums in analytics:** Dashboards me "is hafte kitni API calls" jaisi range queries ke liye pre-computed cumulative counts.
- **Two Sum ka asli roop:** Payments reconciliation me "kaunse do transactions milke is refund ke barabar hain?"

---

## 📚 Free Resources

- **NeetCode Roadmap (Arrays & Hashing section):** https://neetcode.io/roadmap (har problem ka free video solution)
- **LeetCode:** https://leetcode.com/problemset/ (upar wale problem numbers search karo)
- **Python TimeComplexity wiki** (list/dict/set ke har operation ka Big-O): https://wiki.python.org/moin/TimeComplexity
- **CS50x Week 3: Algorithms** (Big-O ka best visual intro): https://cs50.harvard.edu/x/
- **Python `collections` docs** (`Counter`, `defaultdict`, `deque`): https://docs.python.org/3/library/collections.html
- **Abdul Bari, Algorithms playlist** (YouTube pe "Abdul Bari time complexity" search karein, Indian teacher, bahut clear)

---

## ✅ Chapter Checklist

- [ ] Big-O ke 6 common classes example ke saath samjha sakta hoon
- [ ] Code dekh ke time aur space complexity bata sakta hoon
- [ ] `timeit` se list vs set ka experiment kiya
- [ ] List operations ka Big-O (append, insert(0), pop(0), in) yaad hai
- [ ] Prefix sum aur range query O(1) me
- [ ] Hashmap ke 3 patterns: seen set, complement, counting/grouping
- [ ] Two Sum, Group Anagrams, Top K, Product Except Self, Subarray Sum = K bina dekhe likh sakta hoon
- [ ] UMPIRE framework se problem solve karta hoon
- [ ] Boss Fight: `projects/dsa/` me 10 problems + 20 tests GitHub pe push

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  ⚡ HASHMAP HERO  UNLOCKED!  🎉
   +180 XP  ·  Chapter L1-CH14 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L1-CH14
git add . && git commit -m "Complete L1-CH14: DSA 1 Big-O Arrays Hashmaps" && git push
```

## ⏭️ Agle Chapter me...

Hashmap ne extra memory leke speed di. Lekin kya ho agar interviewer bole: "**O(1) extra space** me karo"? 😈 Tab aate hain do chhupe hathiyaar: **Two Pointers** (dono kinaaron se chalo) aur **Sliding Window** (ek khidki jo array pe phisalti hai). Aur saath me **Binary Search**, jo 1 arab items me se answer sirf **30 steps** me dhundh leta hai! 🎯

👉 [L1-CH15: DSA 2: Two Pointers Sliding Window Sorting Binary Search](ch15-dsa-two-pointers-sliding-window-binary-search.md)
