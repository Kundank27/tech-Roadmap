# 🎯 L1-CH15: DSA 2: Two Pointers Sliding Window Sorting Binary Search

> ⏱️ **Time:** 4 din (2 ghante/din) · 🏅 **Badge:** 🎯 Pointer Pro · ⭐ **XP:** 4 × 20 + 100 = 180
> 🎯 **Is chapter ke baad tum kar paoge:** Two pointers aur sliding window se O(n²) problems ko O(n) me, O(1) extra space ke saath solve karna, sorting algorithms ka intuition aur `sorted(key=...)` ka pro use, aur binary search bina off-by-one galti ke likhna.
> 📌 **Pehle ye aana chahiye:** [L1-CH14: DSA 1: Big-O Arrays Hashmaps](ch14-dsa-bigo-arrays-hashmaps.md)

---

## 🎬 Kahani: Ludo, train ki khidki aur "soch ke ek number" 🎲🚆

**Scene 1:** Tum aur tumhari behen ek lambi shelf ke do kinaaron pe khade ho, aur beech me milna hai. Dono ek-ek kadam badhte ho jab tak mil na jao. Shelf ki har kitaab sirf ek baar dekhi gayi. Ye hai **Two Pointers**. 👫

**Scene 2:** Rajdhani express me tum khidki se bahar dekh rahe ho. Khidki 3 kheton jitni chaudi hai. Train aage badhti hai: ek naya khet khidki me aata hai, ek peeche chala jata hai. Tumhe poori duniya dobara nahi dekhni padti, bas jo aaya aur jo gaya. Ye hai **Sliding Window**. 🪟

**Scene 3:** Dost bolta hai "1 se 100 ke beech ek number socha hai." Tum bolte ho 50. "Bada hai." 25. "Chhota." 37... Sirf **7 sawaal** me pakad lete ho. Ye hai **Binary Search**. 🔍

Pichle chapter me hashmap ne extra memory leke speed di thi. Aaj ke teeno hathiyaar **O(1) extra memory** me O(n²) ko O(n) ya O(log n) bana dete hain. Aur beech me hum **sorting** ka andar ka raaz bhi kholenge, kyunki two pointers aur binary search dono ko sorted data chahiye. Is chapter me hum yahi seekhenge.

---

## 📅 Day 1: Two Pointers 👫

### 📖 Samjho

**Two pointers** = do index variables (jaise `left`, `right`) jo array pe ek smart rule se chalte hain. Har step pe kam se kam ek pointer aage badhta hai, isliye total O(n).

**Teen flavours:**

| Flavour | Kaise chalte hain | Kab use karo | Example |
|---|---|---|---|
| **Opposite ends** | `left = 0`, `right = n-1`, beech ki taraf | Sorted array me pair dhundhna, palindrome | #125, #167 |
| **Same direction (slow/fast)** | Dono left se, fast aage dekhta hai, slow likhta hai | In-place filter/shift | #283 |
| **Two arrays** | Har array pe ek pointer | Do sorted lists merge karna | #88 |

**Two Sum II (#167) sorted array pe kyun kaam karta hai?** 🤔
- `nums[left] + nums[right]` bada hai target se → sum ghatana hai → `right` ko left le jao (chhota number).
- Chhota hai → sum badhana hai → `left` ko right le jao.
- Har step pe ek possibility pakka galat hoti hai, use chhod do. Kuch miss nahi hota! ✅

### 💻 Code karo

```python
# LeetCode #125: Valid Palindrome (sirf letters/digits, case ignore)
def is_palindrome(s):
    left, right = 0, len(s) - 1
    while left < right:
        while left < right and not s[left].isalnum():
            left += 1
        while left < right and not s[right].isalnum():
            right -= 1
        if s[left].lower() != s[right].lower():
            return False
        left += 1
        right -= 1
    return True

# LeetCode #167: Two Sum II (sorted input, 1-indexed answer)
def two_sum_sorted(numbers, target):
    left, right = 0, len(numbers) - 1
    while left < right:
        total = numbers[left] + numbers[right]
        if total == target:
            return [left + 1, right + 1]
        if total < target:
            left += 1
        else:
            right -= 1
    return []

# LeetCode #283: Move Zeroes (slow/fast, in-place)
def move_zeroes(nums):
    slow = 0                          # agla non-zero kahan likhna hai
    for fast in range(len(nums)):
        if nums[fast] != 0:
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow += 1
    return nums

# LeetCode #88: Merge Sorted Array (peeche se bharo!)
def merge(nums1, m, nums2, n):
    i, j, write = m - 1, n - 1, m + n - 1
    while j >= 0:
        if i >= 0 and nums1[i] > nums2[j]:
            nums1[write] = nums1[i]
            i -= 1
        else:
            nums1[write] = nums2[j]
            j -= 1
        write -= 1
    return nums1

print(is_palindrome("A man, a plan, a canal: Panama"), is_palindrome("race a car"))
print(two_sum_sorted([2, 7, 11, 15], 9))
print(move_zeroes([0, 1, 0, 3, 12]))
print(merge([1, 2, 3, 0, 0, 0], 3, [2, 5, 6], 3))
```

**Output:**
```
True False
[1, 2]
[1, 3, 12, 0, 0]
[1, 2, 2, 3, 5, 6]
```

**#88 me peeche se kyun?** `nums1` ke aakhir me khaali jagah (`0, 0, 0`) hai. Aage se bharte to `nums1` ke asli numbers overwrite ho jaate. Peeche se bharo to kuch nahi tootta. Ye trick yaad rakho! 🧠

### 🧪 Khud karo (Mission)

- [ ] `is_palindrome` ka short version likho: saaf string banao (`"".join(c.lower() for c in s if c.isalnum())`) aur `== [::-1]` se compare karo. Iska space O(?) hai?
- [ ] **Reverse String (#344):** list of characters ko in-place ulta karo, two pointers se
- [ ] **Squares of a Sorted Array (#977):** `[-4, -1, 0, 3, 10]` → `[0, 1, 9, 16, 100]` O(n) me. Hint: sabse bada square ya to sabse left pe hai ya sabse right pe.
- [ ] 🌶️ **3Sum (#15):** array sort karo, ek number fix karo, baaki do ke liye #167 wala trick. Duplicates skip karna mat bhoolna!

> 💡 **Pro tip:** Sawal me "**sorted array**" aur "**pair/triplet**" dikhe → 90% chance two pointers. "**in-place**" dikhe → slow/fast pointers. 🎯

✅ **Day 1 done?** → `python tracker/progress.py log L1-CH15 1 "two pointers: palindrome, two sum II, move zeroes, merge"` 🔥

---

## 📅 Day 2: Sliding Window 🪟

### 📖 Samjho

**Sliding window** = array ka ek continuous hissa (subarray/substring) jo aage phisalta hai. Har baar poora window dobara nahi ginte, bas **jo aaya use jodo, jo gaya use ghatao**.

**Do types:**

| Type | Window size | Rule | Example |
|---|---|---|---|
| **Fixed** | Hamesha k | Right jodo, left (k peeche wala) ghatao | #643 Max Average Subarray |
| **Variable** | Badhta-ghatta | Right se badhao; shart toote to left se sikodo | #3 Longest Substring Without Repeating |

**Fixed window ka math** (k = 3):
```
nums = [1, 12, -5, -6, 50, 3]
window [1, 12, -5]    sum = 8
slide → +(-6) −(1)    sum = 1     [12, -5, -6]
slide → +50  −12      sum = 39    [-5, -6, 50]
slide → +3   −(-5)    sum = 47    [-6, 50, 3]   ← max ✅
```
Brute force har window ka sum alag se: O(n·k). Sliding: **O(n)**.

**Variable window ka template** (yaad kar lo, bahut kaam aayega):
```
left = 0
for right in range(len(s)):
    window me s[right] jodo
    while window kharab hai:
        window se s[left] nikaalo
        left += 1
    answer update karo (window ab theek hai)
```

**#121 Best Time to Buy and Sell Stock** bhi window jaisa hai: ab tak ka **sabse sasta din** yaad rakho, aaj bechne pe profit check karo. 📈

### 💻 Code karo

```python
# LeetCode #643: Maximum Average Subarray I (fixed window)
def find_max_average(nums, k):
    window = sum(nums[:k])
    best = window
    for right in range(k, len(nums)):
        window += nums[right] - nums[right - k]   # aaya jodo, gaya ghatao
        best = max(best, window)
    return best / k

# LeetCode #3: Longest Substring Without Repeating Characters (variable window)
def length_of_longest_substring(s):
    seen = set()
    left = best = 0
    for right, ch in enumerate(s):
        while ch in seen:            # duplicate aa gaya → window kharab
            seen.remove(s[left])
            left += 1
        seen.add(ch)
        best = max(best, right - left + 1)
    return best

# LeetCode #121: Best Time to Buy and Sell Stock
def max_profit(prices):
    cheapest = float("inf")
    best = 0
    for p in prices:
        cheapest = min(cheapest, p)
        best = max(best, p - cheapest)
    return best

print(find_max_average([1, 12, -5, -6, 50, 3], 4))
print(length_of_longest_substring("abcabcbb"))
print(length_of_longest_substring("pwwkew"))
print(length_of_longest_substring(""))
print(max_profit([7, 1, 5, 3, 6, 4]), max_profit([7, 6, 4, 3, 1]))
```

**Output:**
```
12.75
3
3
0
5 0
```

`"pwwkew"` ka answer 3 (`"wke"`) hai, `"pwke"` nahi, kyunki wo substring nahi (continuous nahi). ⚠️

**#3 dry run (`"abcabcbb"`):**

| right | ch | window (left..right) | best |
|---|---|---|---|
| 0 | a | a | 1 |
| 1 | b | ab | 2 |
| 2 | c | abc | 3 |
| 3 | a | duplicate! 'a' nikalo → bca | 3 |
| 4 | b | 'b' nikalo → cab | 3 |

Har character window me ek baar aata hai aur ek baar jaata hai → **O(n)**, `while` ke bawajood. 😎

### 🧪 Khud karo (Mission)

- [ ] `find_max_average` ko brute force (har window ka `sum()`) se likho aur 1 lakh numbers pe time compare karo
- [ ] `max_profit` ko kaagaz pe `[2, 4, 1, 7]` ke liye dry run karo (answer 6: 1 pe khareedo, 7 pe becho)
- [ ] **Contains Duplicate II (#219):** kya do same numbers hain jinke index ka farak ≤ k? Size-k window + set
- [ ] 🌶️ **Longest Repeating Character Replacement (#424):** window valid hai jab `window_size − max_freq ≤ k`. Variable window + `Counter`.

> 💡 **Pro tip:** Sawal me "**continuous subarray/substring**" + "**longest/shortest/max/min**" dikhe → sliding window socho. 🪟

✅ **Day 2 done?** → `python tracker/progress.py log L1-CH15 2 "sliding window fixed + variable, stock"` 🔥

---

## 📅 Day 3: Sorting: andar ka raaz aur `sorted(key=)` ka jaadu 🃏

### 📖 Samjho

Real life me tum khud sort nahi likhoge, `sorted()` use karoge. Lekin interview me **intuition** poochha jata hai, aur `key=` ka pro use roz kaam aata hai.

**Teen classic algorithms (taash ke patte ki tarah socho 🃏):**

| Algorithm | Idea | Best | Worst | Stable? |
|---|---|---|---|---|
| **Bubble sort** | Padosiyon ko compare karke swap; bade number "bulbule" ki tarah upar aate hain | O(n) | O(n²) | ✅ |
| **Insertion sort** | Haath ke patte: har naya patta sahi jagah ghusao | O(n) | O(n²) | ✅ |
| **Merge sort** | Aadha-aadha baanto, dono sort karo, phir merge (#88 wala trick!) | O(n log n) | O(n log n) | ✅ |
| Quick sort | Ek "pivot" chuno, chhote left, bade right | O(n log n) | O(n²) | ❌ |
| **Timsort** (Python) | Merge + insertion ka smart mix | O(n) | O(n log n) | ✅ |

**Merge sort O(n log n) kyun?** Array ko aadha karte-karte log n "levels" bante hain, aur har level pe merge me total n kaam. n × log n. 🌳

**Stable sort** = barabar wali cheezon ka original order bana rehta hai. Example: students pehle naam se sorted hain; ab marks se sort karo. Stable sort me same marks wale abhi bhi naam ke order me rahenge. Python ka `sorted` **stable** hai. ✅

**`sorted()` vs `.sort()`:**
- `sorted(x)` → **naya** list deta hai, original nahi badalta. Kisi bhi iterable pe chalta hai.
- `x.sort()` → **wahi** list badalta hai, `None` return karta hai. ⚠️ `x = x.sort()` = classic bug!

**`key=` ka jaadu:** har item ke liye ek "sort karne wali value" nikaalo.

```python
sorted(words, key=len)                       # length se
sorted(students, key=lambda s: s["marks"])   # dict ki field se
sorted(students, key=lambda s: (-s["marks"], s["name"]))  # marks ulta, phir naam A-Z
```

### 💻 Code karo

```python
def bubble_sort(arr):
    arr = arr[:]                          # original mat chhedo
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:                   # kuch swap nahi hua → already sorted
            break
    return arr

def insertion_sort(arr):
    arr = arr[:]
    for i in range(1, len(arr)):
        card = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > card:   # bade patton ko right khisakao
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = card
    return arr

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left, right = merge_sort(arr[:mid]), merge_sort(arr[mid:])
    merged, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:           # <= se stable rehta hai
            merged.append(left[i]); i += 1
        else:
            merged.append(right[j]); j += 1
    return merged + left[i:] + right[j:]

data = [5, 2, 9, 1, 5, 6]
print(bubble_sort(data), insertion_sort(data), merge_sort(data))

students = [
    {"name": "Riya", "marks": 88},
    {"name": "Aman", "marks": 92},
    {"name": "Kabir", "marks": 88},
    {"name": "Zoya", "marks": 92},
]
ranked = sorted(students, key=lambda s: (-s["marks"], s["name"]))
for s in ranked:
    print(s["name"], s["marks"])

words = ["banana", "kiwi", "apple", "fig"]
print(sorted(words, key=len))
print(sorted(words, key=len, reverse=True))
```

**Output:**
```
[1, 2, 5, 5, 6, 9] [1, 2, 5, 5, 6, 9] [1, 2, 5, 5, 6, 9]
Aman 92
Zoya 92
Kabir 88
Riya 88
['fig', 'kiwi', 'apple', 'banana']
['banana', 'apple', 'kiwi', 'fig']
```

Dekho: `"kiwi"` aur `"apple"` ki length alag hai, lekin `reverse=True` me bhi `apple` (5) `kiwi` (4) se pehle aaya. Aur agar do words ki length same hoti, to stable sort unka original order rakhta. ✅

### 🐛 Bug dhundho

```python
marks = [72, 95, 88]
marks = marks.sort()
print(marks[0])
```

`TypeError: 'NoneType' object is not subscriptable`. `.sort()` list ko in-place sort karke `None` return karta hai, aur humne `marks` me `None` rakh diya! Fix: sirf `marks.sort()` likho, ya `marks = sorted(marks)`. ✅

### 🧪 Khud karo (Mission)

- [ ] `bubble_sort` me ek counter lagao: `[1, 2, 3, 4, 5]` (already sorted) pe kitne comparisons? `[5, 4, 3, 2, 1]` pe? Best vs worst case khud dekho.
- [ ] IPL players ki list (`name`, `runs`, `strike_rate`) ko runs ulta, phir strike rate ulta se sort karo
- [ ] **Sort Colors (#75):** sirf 0, 1, 2 wala array ek pass me sort karo (Dutch National Flag, 3 pointers) 🇳🇱
- [ ] 🌶️ **Merge Intervals (#56):** `[[1,3],[2,6],[8,10],[15,18]]` → `[[1,6],[8,10],[15,18]]`. Pehle start se sort karo, phir merge.

> 💡 **Fun fact:** Comparison-based sorting O(n log n) se tez **ho hi nahi sakti** (mathematically proven). Lekin agar numbers chhote range me hon (jaise 0-100 marks), to **counting sort** O(n) me kar deta hai, jaise pichle chapter ka bucket trick! 🪣

✅ **Day 3 done?** → `python tracker/progress.py log L1-CH15 3 "bubble, insertion, merge sort, sorted key, stability"` 🔥

---

## 📅 Day 4: Binary Search: har sawaal me aadha khatam 🔍

### 📖 Samjho

**Binary search** = **sorted** data me beech wala element dekho. Target chhota hai to left aadha, bada hai to right aadha. Har step pe problem aadhi → **O(log n)**.

| Items | Linear search (worst) | Binary search (worst) |
|---|---|---|
| 100 | 100 | 7 |
| 10 lakh | 10,00,000 | 20 |
| 1 arab | 1,00,00,00,000 | 30 🤯 |

**Sabse safe template** (closed interval `[lo, hi]`):

```python
lo, hi = 0, len(nums) - 1
while lo <= hi:
    mid = (lo + hi) // 2
    if nums[mid] == target: return mid
    if nums[mid] < target: lo = mid + 1
    else: hi = mid - 1
return -1   # nahi mila; aur lo = jahan target hona chahiye tha
```

**3 baatein jo off-by-one bugs rokti hain:**
1. `while lo <= hi` (closed interval me `<=`, warna ek element miss).
2. `lo = mid + 1` / `hi = mid - 1` (mid ko dobara mat dekho, warna infinite loop).
3. Loop khatam hone pe `lo` = **insertion point** (#35 ka answer free me!).

**"First True" pattern (#278 First Bad Version):** jab answer ek boolean ka pehla `True` ho (`F F F T T T`), to:

```
lo, hi = 1, n
while lo < hi:
    mid = (lo + hi) // 2
    if is_bad(mid): hi = mid       # mid khud answer ho sakta hai, rakho
    else: lo = mid + 1
return lo
```

Python me ready-made bhi hai: `bisect.bisect_left(nums, x)` = pehla index jahan `x` daal sakte ho (sorted order na toote). 🎁

### 💻 Code karo

```python
import bisect

# LeetCode #704: Binary Search
def binary_search(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

# LeetCode #35: Search Insert Position
def search_insert(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return lo                     # loop ke baad lo = insertion point

# LeetCode #278: First Bad Version ("first True" pattern)
def first_bad_version(n, is_bad):
    lo, hi = 1, n
    calls = 0
    while lo < hi:
        mid = (lo + hi) // 2
        calls += 1
        if is_bad(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo, calls

nums = [-1, 0, 3, 5, 9, 12]
print(binary_search(nums, 9), binary_search(nums, 2))
print(search_insert([1, 3, 5, 6], 5), search_insert([1, 3, 5, 6], 2), search_insert([1, 3, 5, 6], 7))
print(bisect.bisect_left([1, 3, 5, 6], 2))

answer, calls = first_bad_version(1_000_000_000, lambda v: v >= 723_456_789)
print(f"Pehla bad version: {answer:,} ({calls} calls me!)")
```

**Output:**
```
4 -1
2 1 4
1
Pehla bad version: 723,456,789 (30 calls me!)
```

1 arab versions, sirf **30 checks**. Yahi binary search ki taakat hai! 🚀

**Binary search on answer** (Medium/Hard ka secret 🤫): kabhi-kabhi array sorted nahi hota, lekin **answer ki range** sorted hoti hai. Jaise "Koko Eating Bananas (#875)": speed `k` badhao to ghante kam hote hain (monotonic). To `k` pe binary search karo: "kya is speed se h ghante me ho jayega?" → first True!

### 🧪 Khud karo (Mission)

- [ ] `binary_search` me `print(lo, mid, hi)` daal ke `[1..100]` me 37 dhundho. Kitne steps? (log₂100 ≈ 7)
- [ ] `bisect_left` aur `bisect_right` ka fark `[1, 2, 2, 2, 3]` pe `2` ke liye dekho
- [ ] **Sqrt(x) (#69):** bina `**0.5` ke, binary search se integer square root (8 → 2)
- [ ] 🌶️ **Koko Eating Bananas (#875):** `piles = [3, 6, 7, 11], h = 8` → answer 4. Binary search on answer!

> 💡 **Fun fact:** Java ki standard library me binary search ka ek bug ~9 saal tak raha: `(lo + hi) / 2` bade numbers pe integer overflow kar jaata tha! Fix: `lo + (hi - lo) / 2`. Python ke int me overflow nahi hota, lekin interview me ye baat bolna impressive lagta hai. 😎

✅ **Day 4 done?** → `python tracker/progress.py log L1-CH15 4 "binary search, insert position, first bad version"` 🔥

---

## 📝 Complete Revision Notes

> Ek page me poora chapter. 🎯

### 1. Two Pointers
- **Definition:** Do indexes jo ek rule se chalte hain; har step pe kam se kam ek aage → O(n), O(1) space.
- **Opposite ends:** sorted pair-sum (#167), palindrome (#125), container/3Sum.
- **Slow/fast:** in-place filter/shift (#283: slow = agla likhne ka index).
- **Two arrays:** merge (#88: **peeche se** bharo).

### 2. Sliding Window
- **Definition:** Continuous subarray/substring jo phisalta hai; jo aaya jodo, jo gaya ghatao.
- **Fixed size k:** `window += nums[r] - nums[r-k]` → O(n) (#643).
- **Variable:** right se badhao, `while` shart toote left se sikodo, phir answer update (#3).
- **Running min/max:** stock (#121): `cheapest = min(...)`, `best = max(best, p - cheapest)`.

### 3. Sorting
- Bubble/Insertion: O(n²), stable, already-sorted pe O(n). Merge: O(n log n) hamesha, stable, O(n) extra space. Quick: average O(n log n), worst O(n²).
- Python `sorted`/`.sort()` = **Timsort**, O(n log n), **stable**.
- `sorted()` naya list; `.sort()` in-place, returns `None`.
- `key=` se sort value nikaalo; multiple keys = tuple; ulta number = `-x`; `reverse=True`.
- Comparison sort ki lower bound O(n log n); chhoti range me counting/bucket sort O(n).

### 4. Binary Search
- **Shart:** sorted data (ya monotonic yes/no condition).
- **Template:** `lo, hi = 0, n-1; while lo <= hi; mid = (lo+hi)//2; lo = mid+1 / hi = mid-1`.
- Loop ke baad `lo` = insertion point (#35).
- **First True:** `while lo < hi`, true → `hi = mid`, false → `lo = mid + 1` (#278).
- `bisect.bisect_left / bisect_right` ready-made.
- **Binary search on answer:** answer ki range monotonic ho to (Koko #875).

### Cheat-sheet: sawal me ye dikhe to...

| Clue | Pattern | Complexity |
|---|---|---|
| Sorted array + pair/target sum | Two pointers (opposite) | O(n), O(1) |
| In-place, order rakhna, "move/remove" | Slow/fast pointers | O(n), O(1) |
| Do sorted arrays | Merge pointers | O(m+n) |
| Continuous subarray, size k | Fixed sliding window | O(n) |
| Longest/shortest substring with condition | Variable sliding window | O(n) |
| Sorted + "find/position" | Binary search | O(log n) |
| "Minimum speed/capacity jo kaam kar jaye" | Binary search on answer | O(n log range) |
| Intervals, "merge/overlap" | Sort by start, phir scan | O(n log n) |

### ⚠️ Common galtiyan
1. Two pointers unsorted array pe lagana (#1 Two Sum ke liye hashmap chahiye, #167 sorted hai isliye pointers).
2. `while left < right` ki jagah `<=` (palindrome me same char khud se compare, harmless; lekin pair problems me same element do baar).
3. Sliding window me window size `right - left + 1` ki jagah `right - left` likhna.
4. "Substring" (continuous) aur "subsequence" (order same, gaps allowed) mix karna.
5. `x = x.sort()` → `None`.
6. Binary search me `lo = mid` (bina +1) `while lo <= hi` ke saath → infinite loop.
7. `#88` aage se merge karna → data overwrite.

### 🔑 Yaad rakhne wali 5 baatein
1. Sorted + pair → two pointers. Continuous + longest → sliding window. Sorted + find → binary search.
2. Teeno patterns ka goal: O(n²) → O(n) ya O(log n), O(1) extra space ke saath.
3. Python ka sort stable hai; multi-key sort = `key=lambda x: (a, -b)`.
4. Binary search: `<=` + `mid±1`, aur end me `lo` = insertion point.
5. Dry run kaagaz pe karo; off-by-one bugs wahi pakde jaate hain.

---

## 🧠 Quiz Time

**Q1.** `[1, 3, 4, 6, 8, 11]` me target 10 ke liye `two_sum_sorted` ke pointers kaise chalenge?
<details><summary>Answer dekho 👀</summary>

1+11=12 (bada) → right ghatao; 1+8=9 (chhota) → left badhao; 3+8=11 (bada) → right ghatao; 3+6=9 (chhota) → left badhao; 4+6=10 ✅ → `[3, 4]` (1-indexed).
</details>

**Q2.** Output kya hoga?
```python
print(sorted(["bb", "a", "ccc", "dd"], key=len))
```
<details><summary>Answer dekho 👀</summary>

`['a', 'bb', 'dd', 'ccc']`. Length se sort; `"bb"` aur `"dd"` same length ke hain, stable sort ne original order (`bb` pehle) rakha.
</details>

**Q3.** "Longest substring without repeating characters" me `while` loop ke bawajood O(n) kyun hai?
<details><summary>Answer dekho 👀</summary>

Har character window me **ek baar aata** (right se) aur **zyada se zyada ek baar jaata** (left se). Total ~2n operations = O(n).
</details>

**Q4.** 🐛 Bug dhundho:
```python
def bs(nums, t):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] == t: return mid
        if nums[mid] < t: lo = mid + 1
        else: hi = mid - 1
    return -1
print(bs([5], 5))
```
<details><summary>Answer dekho 👀</summary>

`-1` print hoga, jabki `0` aana chahiye. `lo = hi = 0` pe `while lo < hi` chala hi nahi. Closed interval template me `while lo <= hi` chahiye.
</details>

**Q5.** 2²⁰ ≈ 10 lakh. 10 lakh sorted items me binary search worst case kitne steps lega?
<details><summary>Answer dekho 👀</summary>

Lagbhag **20**. Har step aadha karta hai, aur log₂(10⁶) ≈ 20.
</details>

**Q6.** Stable sort ka ek real example do jahan ye matter karta hai.
<details><summary>Answer dekho 👀</summary>

Flipkart order list pehle date se sorted hai; ab "status" se sort karo. Stable sort me har status ke andar orders date order me hi rahenge. Unstable me date order bigad sakta hai.
</details>

**Q7.** `max_profit([3, 2, 6, 1, 4])` kya dega?
<details><summary>Answer dekho 👀</summary>

`4`. 2 pe khareedo, 6 pe becho. (1 pe khareed ke 4 pe bechne se sirf 3.)
</details>

---

## 👾 Boss Fight: "Pattern Hunter": DSA Armory Level 2 🏹

**Mission:** Pichle chapter ka `projects/dsa/` aage badhao. 4 nayi files, 14 problems, aur ek "pattern detector" cheat-sheet jo tum interview se pehle padhoge.

**Steps:**
1. Ye files banao (har ek ke saath `test_*.py`):
   ```
   projects/dsa/
   ├── two_pointers.py     # 125, 167, 283, 88, 977, 344
   ├── sliding_window.py   # 121, 643, 3, 219
   ├── sorting.py          # bubble, insertion, merge sort + 75 Sort Colors
   └── binary_search.py    # 704, 35, 278, 69
   ```
2. `sorting.py` ke tests me Python ke `sorted()` se compare karo, 100 random lists pe (`random.sample`). Isse **property-based testing** kehte hain: "mera answer hamesha `sorted()` jaisa ho."
3. `first_bad_version` ke test me check karo ki calls ≤ 31 hain (n = 1 arab).
4. `projects/dsa/PATTERNS.md` banao: Revision Notes wali "clue → pattern" table apne shabdon me, aur har pattern ke liye ek template code.
5. LeetCode pe kam se kam 6 problems submit karo; README me links + "Accepted" status.

**Done ki pehchaan (acceptance criteria):**
- [ ] 14+ functions, har ek ke docstring me LeetCode number + pattern + Big-O
- [ ] Sab tests green (`pytest projects/dsa -q`)
- [ ] Sorting ke random tests 100 lists pe pass
- [ ] `PATTERNS.md` me kam se kam 6 patterns with template
- [ ] Koi solution O(n²) nahi (bubble/insertion sort ko chhod ke, wo jaan-boojh ke hain)

**🌶️ Bonus:** **3Sum (#15)** aur **Koko Eating Bananas (#875)** bhi solve karo, tests ke saath. Ye dono Medium hain aur interviews me bahut aate hain. 🌶️🌶️

> Commit karo: `git add projects/dsa && git commit -m "Boss fight: pattern hunter (two pointers, window, sorting, binary search)" && git push`

---

## 💼 Interview Corner

### Problem table

| # | Problem | Level | Pattern | Approach (1 line) | Time / Space |
|---|---|---|---|---|---|
| 125 | Valid Palindrome | Easy | Two pointers (opposite) | Non-alnum skip, lowercase compare | O(n) / O(1) |
| 283 | Move Zeroes | Easy | Slow/fast | Non-zero ko `slow` pe swap | O(n) / O(1) |
| 88 | Merge Sorted Array | Easy | Two arrays | Peeche se bharo | O(m+n) / O(1) |
| 167 | Two Sum II | Medium | Two pointers (opposite) | Sum bada → right−−, chhota → left++ | O(n) / O(1) |
| 121 | Best Time to Buy and Sell Stock | Easy | Running min | `best = max(best, p − cheapest)` | O(n) / O(1) |
| 643 | Maximum Average Subarray I | Easy | Fixed window | Aaya jodo, gaya ghatao | O(n) / O(1) |
| 3 | Longest Substring Without Repeating Characters | Medium | Variable window | Set + left sikodo | O(n) / O(k) |
| 704 | Binary Search | Easy | Binary search | Closed interval template | O(log n) / O(1) |
| 35 | Search Insert Position | Easy | Binary search | Loop ke baad `lo` | O(log n) / O(1) |
| 278 | First Bad Version | Easy | First True | `hi = mid` / `lo = mid + 1` | O(log n) / O(1) |

### Poora solution 1: Container With Most Water (#11, Medium, two pointers ka favourite)

```python
def max_area(height: list[int]) -> int:
    left, right = 0, len(height) - 1
    best = 0
    while left < right:
        width = right - left
        best = max(best, width * min(height[left], height[right]))
        if height[left] < height[right]:   # chhoti deewar badlo, wahi limit hai
            left += 1
        else:
            right -= 1
    return best
```

**Kyun chhoti deewar hatate hain?** Paani ki height chhoti deewar tay karti hai. Badi deewar ko andar laaoge to width ghategi aur height phir bhi chhoti deewar se zyada nahi hogi, matlab kabhi behtar nahi ho sakta. Isliye chhoti wali chhodo. 💧

### Poora solution 2: Longest Substring, dict version (faster jump)

```python
def length_of_longest_substring(s: str) -> int:
    last_seen: dict[str, int] = {}
    left = best = 0
    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1          # seedha duplicate ke aage jump
        last_seen[ch] = right
        best = max(best, right - left + 1)
    return best
```

Set version me left ek-ek kadam chalta hai; is version me seedha jump karta hai. Dono O(n), lekin ye follow-up me impress karta hai.

### Poora solution 3: Koko Eating Bananas (#875, binary search on answer)

```python
import math

def min_eating_speed(piles: list[int], h: int) -> int:
    def can_finish(k: int) -> bool:
        return sum(math.ceil(p / k) for p in piles) <= h

    lo, hi = 1, max(piles)
    while lo < hi:                 # "first True" pattern
        mid = (lo + hi) // 2
        if can_finish(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo
```

`min_eating_speed([3, 6, 7, 11], 8)` → `4`. Complexity: O(n · log(max(piles))).

### Conceptual sawal

| Sawal | Short answer |
|---|---|
| Merge sort vs Quick sort? | Merge: hamesha O(n log n), stable, O(n) extra space. Quick: average tez (cache-friendly), worst O(n²), in-place, unstable. |
| Python kaunsa sort use karta hai? | Timsort: merge + insertion hybrid, stable, O(n log n) worst, already-sorted runs pe O(n). |
| Binary search ki shart? | Sorted data ya monotonic condition (F F F T T T). |
| Subarray vs subsequence? | Subarray continuous hai; subsequence me order same lekin beech ke elements skip ho sakte hain. |
| Sliding window kab kaam nahi karta? | Jab negative numbers ho aur "sum ≥ k" jaisi shart ho (window sikodne pe sum badh bhi sakta hai). Tab prefix sum + hashmap/deque. |

---

## 🌍 Real Duniya me

- **Rate limiting (sliding window):** API gateway "last 60 seconds me 100 requests" ka hisaab sliding window se rakhta hai. Ye tum Level 2 me khud banaoge (L2-CH15). 🚦
- **`git bisect` (binary search):** 1000 commits me kaunsa commit bug laaya? Git binary search karke ~10 checks me bata deta hai. Bilkul First Bad Version! 🐛
- **Database indexes:** B-tree index binary search jaisa hi kaam karta hai, isliye `WHERE id = 42` crores rows me bhi milliseconds me.
- **LLM context management:** Chatbot me "last N tokens" ki **sliding window** history rakhte hain taaki context window overflow na ho (L1-CH17 me karoge).
- **Log analysis:** Monitoring tools "last 5 minute me error rate" sliding window se nikaalte hain.

---

## 📚 Free Resources

- **NeetCode Roadmap** (Two Pointers, Sliding Window, Binary Search sections): https://neetcode.io/roadmap
- **VisuAlgo** (sorting aur binary search ka animation, bahut mast): https://visualgo.net/en
- **Python Sorting HOW TO** (official, `key=`, stability, multi-key): https://docs.python.org/3/howto/sorting.html
- **Python `bisect` docs:** https://docs.python.org/3/library/bisect.html
- **CS50x Week 3** (merge sort ka best explanation): https://cs50.harvard.edu/x/
- **LeetCode Explore: Binary Search card** (LeetCode pe "Explore Binary Search" search karein)

---

## ✅ Chapter Checklist

- [ ] Two pointers ke 3 flavours (opposite, slow/fast, two arrays) example ke saath
- [ ] #125, #167, #283, #88 bina dekhe
- [ ] Fixed aur variable sliding window ka template yaad hai
- [ ] #121, #643, #3 bina dekhe
- [ ] Bubble, insertion, merge sort ka intuition + Big-O + stability
- [ ] `sorted(key=lambda x: (-a, b))` multi-key sorting
- [ ] Binary search template bina off-by-one ke; `lo` = insertion point
- [ ] "First True" pattern (#278) aur binary search on answer ka idea
- [ ] Boss Fight: 14 problems + `PATTERNS.md` GitHub pe push

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  🎯 POINTER PRO  UNLOCKED!  🎉
   +180 XP  ·  Chapter L1-CH15 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L1-CH15
git add . && git commit -m "Complete L1-CH15: DSA 2 Two Pointers Sliding Window Sorting Binary Search" && git push
```

## ⏭️ Agle Chapter me...

Ab tak tumne computer ko har rule **khud** likh ke diya: "agar ye, to wo." Lekin agar rules itne ho ki likh hi na sako? Jaise "ye email spam hai ya nahi" ya "is ghar ki keemat kitni hogi"? 🤔 Agle chapter me computer **examples dekh ke khud rules seekhega**. Welcome to **Machine Learning**! 🤖 Pehla model, pehla accuracy score, aur ek dhoka jo har beginner khata hai: **overfitting**. 😱

👉 [L1-CH16: Machine Learning ka Intro](ch16-machine-learning-intro.md)
