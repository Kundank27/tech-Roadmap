# 🔗 L2-CH07: DSA 3: Linked List Stack Queue

> ⏱️ **Time:** 4 din (2 ghante/din) · 🏅 **Badge:** 🔗 Chain Linker · ⭐ **XP:** 4 × 20 + 100 = 180
> 🎯 **Is chapter ke baad tum kar paoge:** Linked list ko pointers ke saath confidently todna-jodna (reverse, merge, cycle, nth-from-end), stack aur queue ko sahi jagah use karna, `deque` ka pro use, aur monotonic stack se "next greater" type problems O(n) me solve karna. Plus 10 LeetCode classics.
> 📌 **Pehle ye aana chahiye:** [L1-CH15: DSA 2: Two Pointers Sliding Window Binary Search](../01-level-1-foundation/ch15-dsa-two-pointers-sliding-window-binary-search.md), [L1-CH06: OOP](../01-level-1-foundation/ch06-oop-classes-objects.md)

---

## 🎬 Kahani: Train ke coaches, shaadi ki plates aur IRCTC ki line 🚂🍽️🎫

**Scene 1: Railway yard** 🚂. Ek train ke coaches ek doosre se **coupling** se jude hain. Har coach ko sirf apne **agle** coach ka pata hai. Beech me naya coach jodna? Bas do couplings kholo, naya coach lagao. Baaki 20 coaches ko hilana nahi padta! Lekin 15th coach tak pahunchna? Engine se ek-ek karke chalna padega. Ye hai **Linked List**. 🔗

**Scene 2: Shaadi ka buffet** 🍽️. Plates ka dher. Waiter upar se plate rakhta hai, tum upar se uthate ho. Jo **sabse baad** me rakhi, wo **sabse pehle** uthi. Ye hai **Stack** (LIFO: Last In, First Out).

**Scene 3: Tatkal ticket ki line** 🎫. Jo pehle aaya, wo pehle ticket le ke gaya. Beech me ghusna mana hai! 😤 Ye hai **Queue** (FIFO: First In, First Out).

Sunne me simple lagte hain, lekin ye teeno har jagah hain: browser ka back button (stack), printer ke jobs (queue), Python ka function call (stack), LLM servers pe requests (queue), aur Git ki commit history (linked list jaisa!). Interviews me linked list ke sawal **pointer sambhalne ki kabiliyat** test karte hain. Is chapter me hum yahi seekhenge, 10 classic problems ke saath. 💪

---

## 📅 Day 1: Linked List ki neev 🔗

### 📖 Samjho

**Node** = ek dabba jisme do cheezein: **value** aur **next** (agle node ka pata).

```
head
 ↓
[3 | •]──→[7 | •]──→[1 | •]──→ None
```

**Array vs Linked List:**

| Operation | Array (Python list) | Linked List |
|---|---|---|
| i-th element padhna | O(1) ⚡ | O(n) (head se chalo) |
| Shuru me jodna | O(n) (sab khisko) | **O(1)** ⚡ |
| Node pata ho to uske baad jodna/hatana | O(n) | **O(1)** ⚡ |
| Memory | Ek saath, cache-friendly | Bikhri hui, har node ka extra pointer |

**Python me** asli code me tum linked list kam likhoge (`list` aur `deque` kaafi hain), lekin interview aur andar ke systems (LRU cache, memory allocators, blockchain jaisi chains) me ye concept har jagah hai.

**3 golden techniques:**
1. **Pointer ko pehle save karo, phir todo** (warna baaki list kho jaayegi 😱)
2. **Dummy node** (Day 2): head badal sakta hai to ek nakli node shuru me lagao
3. **Slow/fast pointers** (L1-CH15 ka bhai!): slow 1 kadam, fast 2 kadam

**Reverse ka dimaag** 🔄 (#206): har node ka teer ulta karna hai.
```
prev=None  curr=3→7→1
step: next_node = curr.next; curr.next = prev; prev = curr; curr = next_node
```
Teen variables ka juggling: `prev`, `curr`, `next_node`. 🤹

**Middle node** (#876): fast pointer 2 kadam, slow 1 kadam. Jab fast end pe pahunche, slow beech me hoga. Jaise race me tum dost se double speed se bhaago, finish line pe dost aadhe raaste pe hoga! 🏃‍♂️🏃

### 💻 Code karo

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def build(values):                  # [1,2,3] → 1→2→3
    dummy = ListNode()
    tail = dummy
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next

def to_list(head):                  # 1→2→3 → [1,2,3]
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out

# LeetCode #206: Reverse Linked List (iterative)
def reverse_list(head):
    prev, curr = None, head
    while curr:
        next_node = curr.next       # 1) agla save karo
        curr.next = prev            # 2) teer ulta
        prev = curr                 # 3) prev aage
        curr = next_node            # 4) curr aage
    return prev                     # naya head

# Recursive version (interview follow-up)
def reverse_recursive(head):
    if head is None or head.next is None:
        return head
    new_head = reverse_recursive(head.next)
    head.next.next = head           # mere agle wala ab mujhe point kare
    head.next = None
    return new_head

# LeetCode #876: Middle of the Linked List (slow/fast)
def middle_node(head):
    slow = fast = head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow

print(to_list(reverse_list(build([1, 2, 3, 4, 5]))))
print(to_list(reverse_recursive(build([1, 2, 3]))))
print(middle_node(build([1, 2, 3, 4, 5])).val, middle_node(build([1, 2, 3, 4, 5, 6])).val)
```

**Output:**
```
[5, 4, 3, 2, 1]
[3, 2, 1]
3 4
```

Even length (6) pe "doosra middle" (4) mila, jaisa LeetCode #876 chahta hai. ✅

### 🐛 Bug dhundho

```python
def reverse_list(head):
    prev, curr = None, head
    while curr:
        curr.next = prev
        prev = curr
        curr = curr.next     # 🤔
    return prev
```

Sirf 1 node return hoti hai! Kyun? `curr.next = prev` ke baad `curr.next` ab **purana** node (prev) hai, agla nahi. Agla node kho gaya. Fix: `next_node = curr.next` **pehle** save karo. Linked list ka rule #1! 🔑

### 🧪 Khud karo (Mission)

- [ ] Kaagaz pe `1→2→3` ka reverse har step pe `prev`, `curr`, `next_node` likh ke karo
- [ ] `get(head, i)` likho jo i-th value de (ya `None`). Big-O kya hai?
- [ ] `insert_after(node, val)` aur `delete_after(node)` likho. O(1) kyun hain?
- [ ] 🌶️ **Palindrome Linked List (#234):** middle dhundho, aadha reverse karo, dono halves compare karo. O(1) extra space!

> 💡 **Pro tip:** Linked list ke har sawal se pehle kaagaz pe boxes aur teer banao. Seriously. Google ke engineers bhi whiteboard pe yahi karte hain. ✏️📦➡️📦

✅ **Day 1 done?** → `python tracker/progress.py log L2-CH07 1 "linked list basics, reverse, middle"` 🔥

---

## 📅 Day 2: Dummy node, merge, cycle aur nth-from-end 🧩

### 📖 Samjho

**Dummy node trick** 🎭: jab answer ka head badal sakta hai (merge, delete), to ek nakli node `dummy` banao, uske baad answer jodte jao, aur end me `dummy.next` return karo. Head ke liye alag `if` likhne ki zaroorat khatam!

**4 problems, 4 tricks:**

| Problem | Trick | Analogy |
|---|---|---|
| **#21 Merge Two Sorted Lists** | Dummy + do pointers, chhota wala jodo | Do sorted queues ko ek line me milana |
| **#19 Remove Nth From End** | Do pointers ke beech **n ka gap** | Ek dost n kadam aage, jab wo end pe, tum target ke peeche |
| **#141 Linked List Cycle** | **Floyd ka tortoise-hare** 🐢🐇 | Gol track pe tez wala dheere wale ko pakad hi lega |
| **#2 Add Two Numbers** | Digit-by-digit jodo + **carry** | School wala jod, ulte digits me |

**Cycle detection kyun kaam karta hai?** Agar loop hai, to fast pointer loop me ghoomta rahega aur har step pe slow se doori 1 kam hogi. Ek din dono milenge! Loop nahi hai to fast `None` pe pahunch jayega. O(n) time, **O(1) space** (set se karte to O(n) space). 🐢🐇

### 💻 Code karo

```python
class ListNode:
    def __init__(self, val=0, next=None):
        self.val, self.next = val, next

def build(values):
    dummy = tail = ListNode()
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next

def to_list(head):
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out

# LeetCode #21: Merge Two Sorted Lists (dummy node)
def merge_two(l1, l2):
    dummy = tail = ListNode()
    while l1 and l2:
        if l1.val <= l2.val:
            tail.next, l1 = l1, l1.next
        else:
            tail.next, l2 = l2, l2.next
        tail = tail.next
    tail.next = l1 or l2              # jo bacha, seedha jod do
    return dummy.next

# LeetCode #19: Remove Nth Node From End (gap of n)
def remove_nth_from_end(head, n):
    dummy = ListNode(0, head)
    fast = slow = dummy
    for _ in range(n + 1):            # fast ko n+1 aage bhejo
        fast = fast.next
    while fast:
        fast, slow = fast.next, slow.next
    slow.next = slow.next.next        # slow ab target ke theek peeche hai
    return dummy.next

# LeetCode #141: Linked List Cycle (Floyd)
def has_cycle(head):
    slow = fast = head
    while fast and fast.next:
        slow, fast = slow.next, fast.next.next
        if slow is fast:
            return True
    return False

# LeetCode #2: Add Two Numbers (digits ulte order me)
def add_two_numbers(l1, l2):
    dummy = tail = ListNode()
    carry = 0
    while l1 or l2 or carry:
        total = carry + (l1.val if l1 else 0) + (l2.val if l2 else 0)
        carry, digit = divmod(total, 10)
        tail.next = ListNode(digit)
        tail = tail.next
        l1 = l1.next if l1 else None
        l2 = l2.next if l2 else None
    return dummy.next

print(to_list(merge_two(build([1, 2, 4]), build([1, 3, 4]))))
print(to_list(remove_nth_from_end(build([1, 2, 3, 4, 5]), 2)))
print(to_list(remove_nth_from_end(build([1]), 1)))

looped = build([3, 2, 0, -4])
looped.next.next.next.next = looped.next          # -4 wapas 2 ko point kare
print(has_cycle(looped), has_cycle(build([1, 2, 3])))

print(to_list(add_two_numbers(build([2, 4, 3]), build([5, 6, 4]))))   # 342 + 465
print(to_list(add_two_numbers(build([9, 9]), build([1]))))            # 99 + 1
```

**Output:**
```
[1, 1, 2, 3, 4, 4]
[1, 2, 3, 5]
[]
True False
[7, 0, 8]
[0, 0, 1]
```

- `remove_nth_from_end([1], 1)` → `[]`: head hi hat gaya, aur dummy ki wajah se koi special case nahi likhna pada. 🎭
- 342 + 465 = 807 → ulta `[7, 0, 8]` ✅. 99 + 1 = 100 → `[0, 0, 1]`, aakhri carry ne naya node banaya.

### 🧪 Khud karo (Mission)

- [ ] `merge_two` ko recursion se likho (3-4 lines me ho jaata hai!)
- [ ] `has_cycle` ko `set` se likho. Space complexity compare karo
- [ ] **Linked List Cycle II (#142):** cycle kahan se shuru hota hai? (Hint: milne ke baad ek pointer head pe bhejo, dono 1-1 kadam chalao; jahan milein wahi start!)
- [ ] 🌶️ **Merge k Sorted Lists (#23, Hard):** `heapq` me `(val, i, node)` daal ke. Big-O: O(N log k)

> 💡 **Fun fact:** Floyd ka cycle algorithm sirf linked lists ke liye nahi hai. Random number generators me "kab repeat hoga" aur kuch cryptography algorithms (Pollard's rho) me bhi yahi tortoise-hare chalta hai! 🐢🐇

✅ **Day 2 done?** → `python tracker/progress.py log L2-CH07 2 "dummy node, merge, nth from end, Floyd cycle, add two numbers"` 🔥

---

## 📅 Day 3: Stack: plates ka dher 🍽️

### 📖 Samjho

**Stack** = sirf **upar** se daalo (`push`), sirf **upar** se nikaalo (`pop`). LIFO.

Python me `list` hi best stack hai:

| Operation | Code | Big-O |
|---|---|---|
| Push | `stack.append(x)` | O(1) |
| Pop | `stack.pop()` | O(1) |
| Top dekhna | `stack[-1]` | O(1) |
| Khaali? | `not stack` | O(1) |

**Stack har jagah hai:**
- **Undo (Ctrl+Z):** har action stack pe; undo = pop ↩️
- **Browser back button** 🔙
- **Function calls:** Python ka **call stack** (L2-CH08 recursion me detail). `RecursionError` = stack overflow!
- **Brackets check:** VS Code me `(` ka matching `)` kaunsa hai
- **Expression evaluation:** calculator `3 + 4 * 2`

**Pehchaan:** "sabse **recent** cheez se match karna hai" (brackets, undo), ya "**nested** structure" → stack! 🔑

**Min Stack (#155) ka trick:** har push pe "abhi tak ka minimum" bhi saath me rakho. Pop karne pe purana minimum apne aap wapas! O(1) `getMin`.

**Queue using two stacks (#232):** `in_stack` me daalo; nikaalna ho aur `out_stack` khaali ho, to saara `in_stack` ulta karke `out_stack` me daal do. Har element max 2 baar move → **amortized O(1)**. (L1-CH14 ka amortized yaad hai? 😉)

### 💻 Code karo

```python
# LeetCode #20: Valid Parentheses
def is_valid(s):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in s:
        if ch in pairs:                              # closing bracket
            if not stack or stack[-1] != pairs[ch]:
                return False
            stack.pop()
        else:                                        # opening bracket
            stack.append(ch)
    return not stack                                 # sab band hue?

# LeetCode #155: Min Stack
class MinStack:
    def __init__(self):
        self.stack = []                              # (value, ab tak ka min)

    def push(self, val):
        current_min = min(val, self.stack[-1][1]) if self.stack else val
        self.stack.append((val, current_min))

    def pop(self):
        self.stack.pop()

    def top(self):
        return self.stack[-1][0]

    def get_min(self):
        return self.stack[-1][1]

# LeetCode #232: Implement Queue using Stacks
class MyQueue:
    def __init__(self):
        self.in_stack, self.out_stack = [], []

    def push(self, x):
        self.in_stack.append(x)

    def _move(self):
        if not self.out_stack:
            while self.in_stack:
                self.out_stack.append(self.in_stack.pop())

    def pop(self):
        self._move()
        return self.out_stack.pop()

    def peek(self):
        self._move()
        return self.out_stack[-1]

    def empty(self):
        return not self.in_stack and not self.out_stack

print(is_valid("()[]{}"), is_valid("([)]"), is_valid("{[()]}"), is_valid("(("))

ms = MinStack()
for v in [5, 3, 7, 2]:
    ms.push(v)
print("min:", ms.get_min(), end=" → ")
ms.pop()
print("pop ke baad min:", ms.get_min(), "| top:", ms.top())

q = MyQueue()
for v in [1, 2, 3]:
    q.push(v)
print("queue:", q.pop(), q.peek(), q.empty())
```

**Output:**
```
True False True False
min: 2 → pop ke baad min: 3 | top: 7
queue: 1 2 False
```

`"([)]"` False kyun? `[` khula, phir `)` aaya, lekin stack ke top pe `[` hai, `(` nahi. Brackets **cross** ho gaye. ❌

### 🧪 Khud karo (Mission)

- [ ] Ek **Undo/Redo** text editor class banao: `type(text)`, `undo()`, `redo()`. Do stacks lagenge!
- [ ] **Evaluate Reverse Polish Notation (#150):** `["2","1","+","3","*"]` → 9
- [ ] `is_valid` ko ek 10,000 bracket wali string pe chalao. Big-O kya hai?
- [ ] 🌶️ **Decode String (#394):** `"3[a2[c]]"` → `"accaccacc"`. Do stacks (counts aur strings).

> 💡 **Pro tip:** Jab bhi tum recursion likhte ho, Python andar ek stack use kar raha hota hai. Koi bhi recursive solution **apne stack** se iterative banaya ja sakta hai. Interview me ye follow-up bahut aata hai! 🔁

✅ **Day 3 done?** → `python tracker/progress.py log L2-CH07 3 "stack, valid parentheses, min stack, queue via stacks"` 🔥

---

## 📅 Day 4: Queue, Deque aur Monotonic Stack 🎫📉

### 📖 Samjho

**Queue** = peeche se daalo, aage se nikaalo. FIFO.

⚠️ **`list.pop(0)` mat use karo** (O(n), L1-CH14!). Python me **`collections.deque`** (double-ended queue) use karo:

| Operation | `deque` | Big-O |
|---|---|---|
| Peeche jodo | `dq.append(x)` | O(1) |
| Aage se nikaalo | `dq.popleft()` | **O(1)** |
| Aage jodo | `dq.appendleft(x)` | O(1) |
| Peeche se nikaalo | `dq.pop()` | O(1) |
| Last N hi rakho | `deque(maxlen=N)` | auto-drop 🪄 |

**Queue kahan?** Printer jobs, **BFS** (L2-CH08 trees, L3-CH14 graphs), task queues (Celery/Redis, L4-CH01), **LLM request queues** jab GPU busy ho. `deque(maxlen=N)` = chatbot ki "last N messages" history (L1-CH17)! 💬

**Monotonic Stack** 📉 (interview ka chhupa rustam): ek stack jisme elements hamesha **ek order me** (badhte ya ghatte) rehte hain. Naya element aaye aur order tode, to top wale pop karo. **Har pop = kisi ka jawab mil gaya!**

**Daily Temperatures (#739):** har din ke liye: kitne din baad zyada garmi padegi?
```
temps  = [73, 74, 75, 71, 69, 72, 76, 73]
answer = [ 1,  1,  4,  2,  1,  1,  0,  0]
```
Brute force: har din ke liye aage dekho → O(n²). Monotonic stack: stack me un dino ke **index** rakho jinka jawab abhi nahi mila (temperatures ghatte order me). Nayi garmi aayi → jitne thande din top pe hain, sabka jawab mil gaya! **O(n)** (har index ek baar push, ek baar pop). 🌡️

**Pehchaan:** "**next greater / next smaller** element", "kitne din tak", "stock span" → monotonic stack.

### 💻 Code karo

```python
from collections import deque

# deque: queue + sliding history
tickets = deque()
for name in ["Asha", "Bunty", "Chetan"]:
    tickets.append(name)                  # line me lago
print("Pehla ticket:", tickets.popleft(), "| bache:", list(tickets))

history = deque(maxlen=3)                  # sirf last 3 messages yaad
for msg in ["hi", "kaise ho", "chai?", "haan", "chalo"]:
    history.append(msg)
print("Chat history:", list(history))

# LeetCode #739: Daily Temperatures (monotonic decreasing stack)
def daily_temperatures(temps):
    answer = [0] * len(temps)
    stack = []                             # indexes, jinka jawab pending hai
    for i, t in enumerate(temps):
        while stack and temps[stack[-1]] < t:
            j = stack.pop()
            answer[j] = i - j              # j ko i pe garam din mila 🌡️
        stack.append(i)
    return answer

# Next Greater Element (har element ke right me pehla bada)
def next_greater(nums):
    result = [-1] * len(nums)
    stack = []
    for i, x in enumerate(nums):
        while stack and nums[stack[-1]] < x:
            result[stack.pop()] = x
        stack.append(i)
    return result

print(daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]))
print(next_greater([2, 1, 2, 4, 3]))
```

**Output:**
```
Pehla ticket: Asha | bache: ['Bunty', 'Chetan']
Chat history: ['chai?', 'haan', 'chalo']
[1, 1, 4, 2, 1, 1, 0, 0]
[4, 2, 4, -1, -1]
```

`deque(maxlen=3)` ne "hi" aur "kaise ho" ko apne aap gira diya. Bina koi `if` likhe sliding window history! 🪄

### 🧪 Khud karo (Mission)

- [ ] `list.pop(0)` vs `deque.popleft()` ka `timeit` 1 lakh items pe karo. Farak? ⏱️
- [ ] **Online Stock Span (#901):** aaj tak lagatar kitne din price ≤ aaj ka price tha? Monotonic stack
- [ ] **Sliding Window Maximum (#239, Hard):** `deque` me indexes rakho jinki values ghatte order me hon. O(n)!
- [ ] 🌶️ **Largest Rectangle in Histogram (#84, Hard):** monotonic increasing stack ka king problem 👑

> 💡 **Pro tip:** Monotonic stack ka code hamesha ek jaisa dikhta hai: `for i, x in enumerate(nums): while stack and CONDITION: ... stack.pop() ...; stack.append(i)`. Template yaad karo, sirf CONDITION badalti hai (`<` next greater, `>` next smaller). 🧩

✅ **Day 4 done?** → `python tracker/progress.py log L2-CH07 4 "deque, monotonic stack, daily temperatures"` 🔥

---

## 📝 Complete Revision Notes

> Linked list, stack, queue ek page me. 🔗🍽️🎫

### 1. Linked List
- **Node:** `val` + `next`. Head se traverse, `None` pe khatam.
- **Big-O:** index access O(n); shuru me insert O(1); node pata ho to insert/delete O(1).
- **Techniques:**
  - Pointer todne se pehle `next` save karo
  - **Dummy node** jab head badal sakta ho (merge, delete)
  - **Slow/fast**: middle (#876), cycle (#141), palindrome (#234)
  - **n ka gap**: nth from end (#19)
- **Reverse (#206):** `next_node = curr.next; curr.next = prev; prev = curr; curr = next_node`.
- **Floyd (#141):** slow 1, fast 2; mile to cycle. O(1) space.

### 2. Stack (LIFO)
- Python `list`: `append`, `pop`, `[-1]`, sab O(1).
- Use: brackets (#20), undo, call stack, expression eval (#150), decode string (#394).
- **Min stack (#155):** (value, current_min) pairs.
- **Queue via 2 stacks (#232):** amortized O(1).

### 3. Queue (FIFO) aur Deque
- `collections.deque`: `append`, `popleft`, `appendleft`, `pop`, sab O(1). `list.pop(0)` O(n), avoid!
- `deque(maxlen=N)` = auto sliding history.
- Use: BFS, task queues, request buffers, sliding window max (#239).

### 4. Monotonic Stack
- Stack me indexes, values ek order me. Naya element order tode → pop karo aur jawab likho.
- Next greater (decreasing stack, `<` condition), next smaller (increasing stack).
- Har index ek push + ek pop → O(n).
- Problems: #739, #496/#503, #901, #84.

### Cheat-sheet

| Clue | Data structure / Trick |
|---|---|
| "Reverse", "middle", "cycle" in linked list | Pointers, slow/fast |
| Head badal sakta hai | Dummy node |
| "nth from end" | Do pointers, n ka gap |
| Matching brackets, nested, undo | Stack |
| "Pehle aaya pehle gaya", BFS | `deque` queue |
| "Next greater/smaller", "kitne din baad" | Monotonic stack |
| Last N items yaad rakhne | `deque(maxlen=N)` |

### ⚠️ Common galtiyan
1. `curr.next` badalne se pehle save na karna → list kho gayi.
2. `while fast.next` (bina `fast and`) → `AttributeError: 'NoneType'`.
3. Head delete hone ka case bhoolna (dummy node lagao).
4. Empty stack pe `pop()`/`[-1]` → `IndexError`; pehle `if stack` check.
5. Queue ke liye `list.pop(0)` → O(n²) total.
6. Monotonic stack me values ki jagah indexes rakhna bhool jaana (distance chahiye hota hai).
7. Valid parentheses me end me `return not stack` bhoolna (`"(("` True de dega).

### 🔑 Yaad rakhne wali 5 baatein
1. Linked list = pointers ka khel; kaagaz pe draw karo.
2. Dummy node + slow/fast pointers = 70% linked list problems.
3. Stack = "sabse recent" / nested; queue = "pehle aaya" / BFS.
4. Python me queue = `deque`, kabhi `list.pop(0)` nahi.
5. "Next greater" dikhe → monotonic stack, O(n).

---

## 🧠 Quiz Time

**Q1.** Linked list me 1000th element tak pahunchne ka Big-O? Array me?
<details><summary>Answer dekho 👀</summary>

Linked list: **O(n)** (head se 1000 kadam). Array: **O(1)** (seedha address).
</details>

**Q2.** Output kya hoga?
```python
from collections import deque
d = deque([1, 2, 3], maxlen=3)
d.append(4)
d.appendleft(0)
print(list(d))
```
<details><summary>Answer dekho 👀</summary>

`[0, 2, 3]`. `append(4)` → `[2, 3, 4]` (1 gira). `appendleft(0)` → `[0, 2, 3]` (right se 4 gira, kyunki maxlen 3).
</details>

**Q3.** `is_valid("(]")` kya return karega aur kis line pe?
<details><summary>Answer dekho 👀</summary>

`False`. `]` aaya, stack top `(` hai, `pairs["]"]` = `[` ≠ `(`, to turant `return False`.
</details>

**Q4.** 🐛 Bug dhundho:
```python
def middle_node(head):
    slow = fast = head
    while fast.next:
        slow = slow.next
        fast = fast.next.next
    return slow
```
<details><summary>Answer dekho 👀</summary>

Even length list pe `fast` aakhir me `None` ho jayega, aur `fast.next` → `AttributeError`. Condition `while fast and fast.next` honi chahiye.
</details>

**Q5.** Floyd cycle detection ki space complexity kya hai, aur set wale tarike ki?
<details><summary>Answer dekho 👀</summary>

Floyd: **O(1)** (sirf 2 pointers). Set: **O(n)** (har visited node store).
</details>

**Q6.** `daily_temperatures([30, 40, 50, 60])` aur `([60, 50, 40])` kya denge?
<details><summary>Answer dekho 👀</summary>

`[1, 1, 1, 0]` (har din agla din garam) aur `[0, 0, 0]` (kabhi garam nahi hua).
</details>

**Q7.** Queue using two stacks me `pop` worst case O(n) hai, phir bhi "amortized O(1)" kyun kehte hain?
<details><summary>Answer dekho 👀</summary>

Har element apni poori zindagi me max 2 baar move hota hai (in → out ek baar). n operations ka total kaam O(n), to average per operation O(1).
</details>

---

## 👾 Boss Fight: "Chain Gang": DSA Armory Level 3 🔗👊

**Mission:** `projects/dsa/` me linked list, stack aur queue ka hathiyaar ghar banao: 10 classic problems + ek reusable linked list utility + ek "browser history" mini app.

**Steps:**
1. Files:
   ```
   projects/dsa/
   ├── linked_list.py      # ListNode, build, to_list + 206, 876, 21, 19, 141, 2
   ├── stack_queue.py      # 20, 155, 232, 739
   ├── browser.py          # BrowserHistory (neeche)
   └── tests/test_chain.py
   ```
2. Saare 10 LeetCode problems (#206, #21, #141, #876, #20, #155, #232, #739, #2, #19), har ek ke docstring me pattern + Big-O.
3. **Tests:** har problem ke 2+ tests, edge cases ke saath (khaali list, ek node, head delete, carry wala add, `"(("`).
4. **BrowserHistory** (LeetCode #1472 jaisa): `visit(url)`, `back(steps)`, `forward(steps)`. Do stacks se banao. Naya visit pe forward history saaf!
5. `PATTERNS.md` me linked list/stack/queue/monotonic ke templates jodo.
6. LeetCode pe kam se kam 6 submit karo.

**Done ki pehchaan (acceptance criteria):**
- [ ] 10 problems + BrowserHistory, sab tests green
- [ ] Linked list helpers (`build`, `to_list`) tests me reuse
- [ ] Koi bhi queue `list.pop(0)` use nahi karti
- [ ] Monotonic stack template `PATTERNS.md` me
- [ ] README me problem table (number, pattern, Big-O)

**🌶️ Bonus:** **LRU Cache (#146, Medium, interview favourite!):** doubly linked list + dict se O(1) `get`/`put`. Phir `collections.OrderedDict` wala short version bhi likho aur dono compare karo. 🌶️🌶️

> Commit karo: `git add projects/dsa && git commit -m "Boss fight: chain gang (linked list, stack, queue)" && git push`

---

## 💼 Interview Corner

### Problem table

| # | Problem | Level | Pattern | Approach (1 line) | Time / Space |
|---|---|---|---|---|---|
| 206 | Reverse Linked List | Easy | Pointers | prev/curr/next juggling | O(n) / O(1) |
| 21 | Merge Two Sorted Lists | Easy | Dummy node | Chhota jodo, bacha hua chipka do | O(m+n) / O(1) |
| 141 | Linked List Cycle | Easy | Floyd slow/fast | Mile to cycle | O(n) / O(1) |
| 876 | Middle of the Linked List | Easy | Slow/fast | fast end pe, slow beech | O(n) / O(1) |
| 20 | Valid Parentheses | Easy | Stack | Closing pe top match | O(n) / O(n) |
| 155 | Min Stack | Medium | Stack + state | (val, min) pairs | O(1) / O(n) |
| 232 | Implement Queue using Stacks | Easy | Two stacks | Out khaali ho to in ulta karo | Amortized O(1) |
| 739 | Daily Temperatures | Medium | Monotonic stack | Pending indexes, garmi pe pop | O(n) / O(n) |
| 2 | Add Two Numbers | Medium | Dummy + carry | Digit jod, `divmod(total, 10)` | O(max(m,n)) / O(1) extra |
| 19 | Remove Nth Node From End | Medium | Gap pointers | fast n+1 aage, saath chalo | O(n) / O(1) |

### Poora solution: LRU Cache (#146), interview ka superstar 🌟

```python
class Node:
    def __init__(self, key=0, val=0):
        self.key, self.val = key, val
        self.prev = self.next = None


class LRUCache:
    """get/put dono O(1). dict = seedha node tak; doubly linked list = recency order."""

    def __init__(self, capacity: int):
        self.cap = capacity
        self.map: dict[int, Node] = {}
        self.head, self.tail = Node(), Node()      # dummy dono taraf
        self.head.next, self.tail.prev = self.tail, self.head

    def _remove(self, node):
        node.prev.next, node.next.prev = node.next, node.prev

    def _add_front(self, node):                    # front = sabse recent
        node.next, node.prev = self.head.next, self.head
        self.head.next.prev = node
        self.head.next = node

    def get(self, key: int) -> int:
        if key not in self.map:
            return -1
        node = self.map[key]
        self._remove(node)
        self._add_front(node)                      # use hua → recent
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.map:
            self._remove(self.map[key])
        node = Node(key, value)
        self.map[key] = node
        self._add_front(node)
        if len(self.map) > self.cap:
            lru = self.tail.prev                   # sabse purana
            self._remove(lru)
            del self.map[lru.key]
```

**Interview me kaise bolo:** "O(1) lookup ke liye hashmap, O(1) order update ke liye doubly linked list. Hashmap key se seedha node deta hai, node ko list se nikaal ke front pe lagao. Capacity cross ho to tail ke paas wala (least recently used) hatao." 🎙️

### Conceptual sawal

| Sawal | Short answer |
|---|---|
| Array vs linked list kab? | Random access/cache friendliness → array. Frequent insert/delete jahan position pata ho, ya unknown size chains → linked list. |
| Singly vs doubly linked list? | Doubly me `prev` bhi: O(1) delete (node pata ho to), dono taraf traversal; memory zyada. LRU cache me doubly chahiye. |
| Stack vs queue ke real examples? | Stack: undo, call stack, DFS, parsing. Queue: BFS, job scheduling, request buffering, message brokers. |
| Python me queue kaise banaoge? | `collections.deque` (O(1) dono ends). Threads ke beech: `queue.Queue`; async me `asyncio.Queue`. |
| Monotonic stack kab? | "Next/previous greater ya smaller element" type sawal; har element ek baar push/pop → O(n). |

---

## 🌍 Real Duniya me

- **LRU cache:** Browsers, CDNs, databases aur LLM apps (prompt/response cache) me "sabse purana use hua hatao" policy. Python ka `functools.lru_cache` bhi yahi idea hai! 🗄️
- **Queues in LLM serving:** Jab GPU busy ho, requests queue me wait karti hain. vLLM jaise servers queue + batching se throughput badhate hain (L4-CH05). Message brokers (Kafka, RabbitMQ, Redis) asli duniya ki bade scale ki queues hain (L4-CH01, L4-CH08).
- **Stacks in compilers & parsers:** JSON parser, Python ka interpreter, HTML validators sab brackets ke liye stack use karte hain.
- **Chat history:** `deque(maxlen=N)` jaisa sliding buffer chatbot memory ka sabse simple version hai (L1-CH17).
- **Undo/redo:** Google Docs, Figma, VS Code, sab me do stacks (ya command pattern) ka khel.

---

## 📚 Free Resources

- **NeetCode Roadmap** (Linked List aur Stack sections): https://neetcode.io/roadmap
- **VisuAlgo: Linked List, Stack, Queue animations:** https://visualgo.net/en/list
- **Python `collections.deque` docs:** https://docs.python.org/3/library/collections.html#collections.deque
- **LeetCode Explore: Linked List card** (LeetCode pe "Explore Linked List" search karein)
- **CS50x Week 5: Data Structures** (linked lists, stacks, queues): https://cs50.harvard.edu/x/
- **Abdul Bari: Stack/Queue/Linked List** (YouTube search karein)

---

## ✅ Chapter Checklist

- [ ] ListNode, build/to_list helpers, traversal
- [ ] Reverse (iterative + recursive), middle (slow/fast)
- [ ] Dummy node: merge (#21), remove nth from end (#19)
- [ ] Floyd cycle detection (#141), add two numbers (#2)
- [ ] Stack: valid parentheses (#20), min stack (#155), queue via stacks (#232)
- [ ] `deque` ke saare O(1) operations, `maxlen` trick
- [ ] Monotonic stack template + daily temperatures (#739)
- [ ] LRU cache ka idea (hashmap + doubly linked list)
- [ ] Boss Fight: Chain Gang GitHub pe

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  🔗 CHAIN LINKER  UNLOCKED!  🎉
   +180 XP  ·  Chapter L2-CH07 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L2-CH07
git add . && git commit -m "Complete L2-CH07: DSA 3 Linked List Stack Queue" && git push
```

## ⏭️ Agle Chapter me...

Linked list me har node ka **ek** agla node tha. Ab socho har node ke **do** bachche hon... phir unke do-do... 🌳 Family tree, company ka org chart, computer ke folders, aur JSON data, sab **trees** hain! Aur trees ko samajhne ka jaadu hai **recursion**: ek function jo khud ko call karta hai. 🪞 Agle chapter me recursion ka darr khatam, aur 9 tree problems jo har interview me aate hain!

👉 [L2-CH08: DSA 4: Trees aur Recursion](ch08-dsa-trees-recursion.md)
