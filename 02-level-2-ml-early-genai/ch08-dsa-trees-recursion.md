# 🌳 L2-CH08: DSA 4: Trees aur Recursion

> ⏱️ **Time:** 5 din (2 ghante/din) · 🏅 **Badge:** 🌳 Tree Climber · ⭐ **XP:** 5 × 20 + 100 = 200
> 🎯 **Is chapter ke baad tum kar paoge:** Recursion ko base case + call stack ke saath bina darr ke likhna, binary tree ke DFS (pre/in/post order) aur BFS (level order) traversals, BST ke rules, aur 9 classic tree problems (depth, invert, same, symmetric, level order, validate BST, LCA, kth smallest, diameter) khud solve karna.
> 📌 **Pehle ye aana chahiye:** [L2-CH07: DSA 3: Linked List Stack Queue](ch07-dsa-linked-list-stack-queue.md), [L1-CH04: Functions aur Modules](../01-level-1-foundation/ch04-functions-aur-modules.md)

---

## 🎬 Kahani: Matryoshka gudiya aur khaandaan ka shajra 🪆🌳

Russia ki **Matryoshka** gudiya dekhi hai? Ek gudiya kholo, andar chhoti gudiya. Use kholo, andar aur chhoti... Aakhir me ek itni chhoti gudiya aati hai jo khulti hi nahi. 🪆

"Kitni gudiyaan hain?" ka jawab:
- Agar gudiya khulti hi nahi → **1** (ruk jao! Ye **base case** hai)
- Warna → **1 + (andar wali gudiya me kitni hain)** (ye **recursive case** hai)

Bas! Yahi **recursion** hai: problem ko **apne hi chhote version** se solve karna. 🪞

Ab dadaji ka **khaandaan ka shajra** (family tree) socho. Dadaji ke 2 bete, har bete ke 2 bachche... "Khaandaan me kitne log?" = 1 (dadaji) + (bade bete ki family) + (chhote bete ki family). Har beta apni family khud ginega, same tarike se! 🌳

Computer me trees **har jagah** hain:
- 📁 Tumhare laptop ke **folders** (folder ke andar folder)
- 🌐 Har web page ka **HTML** (`<div>` ke andar `<div>`)
- 📋 **JSON** data (dict ke andar dict)
- 🏢 Company ka **org chart**
- 🗄️ Database **indexes** (B-trees, L1-CH10 yaad hai?)
- 🤖 ML ke **decision trees** aur **Random Forest** (L2-CH03!)

Is chapter me hum recursion ka darr khatam karenge aur trees pe chadhna seekhenge, 9 interview classics ke saath. 🧗

---

## 📅 Day 1: Recursion: function jo khud ko call kare 🪞

### 📖 Samjho

**Recursion ke 2 hisse (dono zaroori!):**
1. **Base case** 🛑: sabse chhota version jiska jawab seedha pata hai. Ise bhoole to function kabhi nahi rukega!
2. **Recursive case** 🔁: problem ko chhota karo aur khud ko call karo, **base case ki taraf badhte hue**.

**Recursion ka "leap of faith"** 🙏: jab `f(n)` likho, maan lo ki `f(n-1)` **sahi kaam karta hai**. Bas socho: "agar mujhe chhote problem ka jawab mil jaaye, to bada kaise banau?" Andar ki gehraai me mat utro!

**Call stack** 📚 (L2-CH07 wala stack!): har function call ek "plate" hai jo stack pe rakhi jaati hai. Function khatam → plate hati. `factorial(3)`:
```
factorial(3)  wait kar raha hai...
  factorial(2)  wait kar raha hai...
    factorial(1)  → 1 (base case!) 🛑
  factorial(2) = 2 × 1 = 2
factorial(3) = 3 × 2 = 6
```

**Python ki limit:** default ~1000 calls gehraai. Zyada hua to `RecursionError: maximum recursion depth exceeded` (stack overflow!). `sys.setrecursionlimit` badha sakte ho, lekin bahut gehri recursion ko loop/explicit stack me badalna behtar.

**Recursion ka chhupa khatra: repeated work** 😱. Naive Fibonacci: `fib(n) = fib(n-1) + fib(n-2)`. `fib(5)` me `fib(2)` 3 baar calculate hota hai! Time **O(2ⁿ)**. Ilaaj: **memoization** (jawab yaad rakho), jo DP ki shuruaat hai (L3-CH15).

### 💻 Code karo

```python
from functools import lru_cache

def factorial(n, depth=0):
    print("  " * depth + f"factorial({n}) call hua")
    if n <= 1:                              # 🛑 base case
        print("  " * depth + "base case! return 1")
        return 1
    result = n * factorial(n - 1, depth + 1)   # 🔁 chhota problem
    print("  " * depth + f"factorial({n}) = {result}")
    return result

factorial(3)

def sum_digits(n):                          # 1234 → 1+2+3+4
    if n < 10:
        return n
    return n % 10 + sum_digits(n // 10)

print("sum_digits(1234) =", sum_digits(1234))

calls = 0
def fib_naive(n):
    global calls
    calls += 1
    if n < 2:
        return n
    return fib_naive(n - 1) + fib_naive(n - 2)

print("fib(25) =", fib_naive(25), "| calls:", f"{calls:,}")

@lru_cache(maxsize=None)                     # 🧠 memoization: jawab yaad rakho
def fib_memo(n):
    if n < 2:
        return n
    return fib_memo(n - 1) + fib_memo(n - 2)

print("fib(90) =", f"{fib_memo(90):,}", "| unique calls:", fib_memo.cache_info().misses)
```

**Output:**
```
factorial(3) call hua
  factorial(2) call hua
    factorial(1) call hua
    base case! return 1
  factorial(2) = 2
factorial(3) = 6
sum_digits(1234) = 10
fib(25) = 75025 | calls: 242,785
fib(90) = 2,880,067,194,370,816,120 | unique calls: 91
```

**Dekho:** 🤯 naive `fib(25)` ne **2.4 lakh calls** kiye! Memo wala `fib(90)` sirf **91** unique calls me. Naive `fib(90)` chalaate to tumhare laptop pe saalon lagte. Ek decorator ne exponential ko linear bana diya. Ye **Dynamic Programming** ka trailer hai! 🎬

### 🧪 Khud karo (Mission)

- [ ] `power(base, exp)` recursion se likho. Phir "fast power" banao: `exp` even ho to `power(base, exp//2)²`. Kitne calls bache? (O(n) → O(log n))
- [ ] `reverse_string(s)` recursion se: `s[-1] + reverse_string(s[:-1])`
- [ ] `factorial(5000)` chalao. Kya hua? Phir ise loop se likho
- [ ] 🌶️ Nested list ko flatten karo recursion se: `[1, [2, [3, 4]], 5]` → `[1, 2, 3, 4, 5]` (Hint: `isinstance(x, list)`)

> 💡 **Pro tip:** Recursion likhte waqt pehle **base case** likho, phir recursive case. Aur khud se poochho: "Kya har call base case ke **kareeb** ja raha hai?" Agar nahi, infinite recursion pakka! 🔁💥

✅ **Day 1 done?** → `python tracker/progress.py log L2-CH08 1 "recursion, base case, call stack, memoization"` 🔥

---

## 📅 Day 2: Binary Tree ki neev 🌳

### 📖 Samjho

**Binary tree** = har node ke **zyada se zyada 2 bachche**: `left` aur `right`.

```
        1          ← root (jad, sabse upar 🙃)
       / \
      2   3        ← 2 aur 3, 1 ke children
     / \
    4   5          ← leaves (koi bachcha nahi)
```

**Vocabulary:**

| Shabd | Matlab |
|---|---|
| **Root** | Sabse upar wala node |
| **Leaf** | Bina bachchon wala node |
| **Depth** of node | Root se kitne kadam neeche |
| **Height / max depth** of tree | Root se sabse door leaf tak nodes ki ginti |
| **Subtree** | Kisi node aur uske saare vanshaj ka chhota tree |

**Tree + recursion = perfect jodi** 💑. Har subtree khud ek tree hai! To lagbhag har tree problem ka template:

```python
def solve(node):
    if node is None:              # 🛑 base case: khaali tree
        return <khaali ka jawab>
    left = solve(node.left)       # 🙏 leap of faith
    right = solve(node.right)
    return <left, right aur node.val se mera jawab>
```

**4 warm-up problems, sab isi template se:**

| Problem | Khaali tree ka jawab | Mera jawab |
|---|---|---|
| **#104 Max Depth** | 0 | 1 + max(left, right) |
| **#226 Invert Tree** | None | left aur right swap, dono ko invert |
| **#100 Same Tree** | dono None → True | values same AND left same AND right same |
| **#101 Symmetric** | - | "mirror" helper: a.left vs b.right, a.right vs b.left |

**LeetCode tree input format:** `[1, 2, 3, None, 5]` = level by level (upar se neeche, left se right), `None` = khaali jagah. Hum ek helper banayenge jo is list se tree bana de.

### 💻 Code karo

```python
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def build_tree(values):
    """LeetCode style level-order list → tree."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root

def to_level_list(root):
    out, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        if node:
            out.append(node.val)
            queue.extend([node.left, node.right])
    return out

# LeetCode #104: Maximum Depth of Binary Tree
def max_depth(node):
    if node is None:
        return 0
    return 1 + max(max_depth(node.left), max_depth(node.right))

# LeetCode #226: Invert Binary Tree
def invert(node):
    if node is None:
        return None
    node.left, node.right = invert(node.right), invert(node.left)
    return node

# LeetCode #100: Same Tree
def is_same(a, b):
    if a is None and b is None:
        return True
    if a is None or b is None or a.val != b.val:
        return False
    return is_same(a.left, b.left) and is_same(a.right, b.right)

# LeetCode #101: Symmetric Tree
def is_symmetric(root):
    def mirror(a, b):
        if a is None and b is None:
            return True
        if a is None or b is None or a.val != b.val:
            return False
        return mirror(a.left, b.right) and mirror(a.right, b.left)
    return mirror(root.left, root.right) if root else True

tree = build_tree([3, 9, 20, None, None, 15, 7])
print("max depth:", max_depth(tree))
print("inverted:", to_level_list(invert(build_tree([4, 2, 7, 1, 3, 6, 9]))))
print("same?", is_same(build_tree([1, 2, 3]), build_tree([1, 2, 3])), is_same(build_tree([1, 2]), build_tree([1, None, 2])))
print("symmetric?", is_symmetric(build_tree([1, 2, 2, 3, 4, 4, 3])), is_symmetric(build_tree([1, 2, 2, None, 3, None, 3])))
```

**Output:**
```
max depth: 3
inverted: [4, 7, 2, 9, 6, 3, 1]
same? True False
symmetric? True False
```

**#226 Invert** ka ek famous kissa hai: Homebrew (Mac ka package manager) ke creator Max Howell ne 2015 me tweet kiya tha ki Google ne unhe reject kar diya kyunki wo whiteboard pe binary tree invert nahi kar paaye. 😅 Ab tum 4 lines me kar sakte ho! 💪

### 🧪 Khud karo (Mission)

- [ ] **Count nodes:** tree me kitne nodes hain? (Template: khaali = 0, warna 1 + left + right)
- [ ] **Sum of leaves** ya **Path Sum (#112):** kya root se leaf tak koi raasta hai jiska sum target ho?
- [ ] **Minimum Depth (#111):** dhyan do, ek taraf khaali ho to wo "leaf" nahi hai! (Tricky edge case 😈)
- [ ] 🌶️ **Subtree of Another Tree (#572):** har node pe `is_same` lagao

> 💡 **Pro tip:** Tree problem pe atke ho? Ek **3-node tree** (root + 2 bachche) aur **khaali tree** pe apna function haath se chalao. 90% bugs yahin pakde jaate hain. ✍️

✅ **Day 2 done?** → `python tracker/progress.py log L2-CH08 2 "binary tree, depth, invert, same, symmetric"` 🔥

---

## 📅 Day 3: Traversals: DFS aur BFS 🚶‍♂️

### 📖 Samjho

Tree ke har node ko ek baar "visit" karna = **traversal**. Do bade tarike:

**DFS (Depth-First Search)** ⬇️: ek raaste pe jitna gehra ja sako jao, phir wapas aao. Stack (ya recursion) se. 3 flavours, bas "root kab visit karna hai" ka farak:

| Order | Sequence | Yaad rakhne ki trick | Use |
|---|---|---|---|
| **Preorder** | Root → Left → Right | Root **pehle** | Tree copy/serialize karna |
| **Inorder** | Left → Root → Right | Root **beech** me | **BST me sorted order!** (Day 4) |
| **Postorder** | Left → Right → Root | Root **baad** me | Bachchon ka jawab pehle chahiye (folder size, delete tree) |

```
        1
       / \
      2   3
     / \
    4   5
Preorder:  1 2 4 5 3
Inorder:   4 2 5 1 3
Postorder: 4 5 2 3 1
```

**BFS (Breadth-First Search)** ↔️: level by level, upar se neeche. **Queue** (`deque`) se. (L2-CH07 ka queue yahan kaam aaya! 🎫)
```
Level order: [[1], [2, 3], [4, 5]]
```

**Kab kya?**
- "Sabse kam gehraai", "level-wise", "right side view" → **BFS**
- "Raasta", "subtree ka jawab", "sorted (BST)" → **DFS**

**Iterative DFS** (recursion ke bina, apne stack se): interview ka favourite follow-up, aur bahut gehre trees me `RecursionError` se bachaav.

### 💻 Code karo

```python
from collections import deque

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

#        1
#       / \
#      2   3
#     / \
#    4   5
root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))

def preorder(node):
    return [node.val] + preorder(node.left) + preorder(node.right) if node else []

def inorder(node):
    return inorder(node.left) + [node.val] + inorder(node.right) if node else []

def postorder(node):
    return postorder(node.left) + postorder(node.right) + [node.val] if node else []

def preorder_iterative(root):
    out, stack = [], [root]
    while stack:
        node = stack.pop()
        if node:
            out.append(node.val)
            stack.append(node.right)      # right pehle daalo...
            stack.append(node.left)       # ...taaki left pehle nikle (LIFO!)
    return out

# LeetCode #102: Binary Tree Level Order Traversal (BFS)
def level_order(root):
    if not root:
        return []
    result, queue = [], deque([root])
    while queue:
        level = []
        for _ in range(len(queue)):       # sirf is level ke nodes
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level)
    return result

print("Preorder :", preorder(root), "| iterative:", preorder_iterative(root))
print("Inorder  :", inorder(root))
print("Postorder:", postorder(root))
print("Level    :", level_order(root))
```

**Output:**
```
Preorder : [1, 2, 4, 5, 3] | iterative: [1, 2, 4, 5, 3]
Inorder  : [4, 2, 5, 1, 3]
Postorder: [4, 5, 2, 3, 1]
Level    : [[1], [2, 3], [4, 5]]
```

`level_order` me `for _ in range(len(queue))` wali line hi jaadu hai: loop shuru hote waqt queue me **sirf ek level** ke nodes hote hain. Unhe nikaalo, unke bachche daalo, agla level ready! 🪄

(Note: `preorder` me `+` se lists jodna samajhne me aasan hai, lekin har call naya list banata hai. Bade trees pe ek shared `out` list me `append` karna zyada efficient hai.)

### 🧪 Khud karo (Mission)

- [ ] **Inorder iterative** likho (stack ke saath; ye preorder se thoda tricky hai: pehle left-left-left jao, phir pop)
- [ ] **Binary Tree Right Side View (#199):** right se khade hoke kya dikhega? BFS me har level ka aakhri node
- [ ] **Zigzag Level Order (#103):** har doosra level ulta
- [ ] 🌶️ Apne laptop ke kisi folder ka **total size** recursion se nikaalo (`pathlib.Path.iterdir()`, `is_dir()`, `stat().st_size`). Ye kaunsa traversal hai? (Postorder! Bachchon ka size pehle.) 📁

> 💡 **Fun fact:** Web crawlers (Google search ke bots) BFS jaisa kaam karte hain: ek page se uske saare links (level 1), phir unke links (level 2)... Aur tumhare VS Code ka "Find in Files" folders pe DFS karta hai! 🕷️

✅ **Day 3 done?** → `python tracker/progress.py log L2-CH08 3 "DFS pre/in/post, iterative, BFS level order"` 🔥

---

## 📅 Day 4: Binary Search Tree (BST) 🔍🌳

### 📖 Samjho

**BST rule** (har node ke liye, poore subtree pe!):
- **Left subtree** ki saari values < node
- **Right subtree** ki saari values > node

```
        8
       / \
      3   10
     / \    \
    1   6    14
```

Yaani BST = **binary search (L1-CH15) ka tree roop**! Har node pe "chhota hai to left, bada hai to right." Balanced BST me search/insert O(log n). ⚡

⚠️ **Balanced** zaroori hai. Sorted order me insert karo (1, 2, 3, 4...) to tree ek lambi line ban jaata hai (linked list jaisa), aur sab O(n)! Isliye asli systems self-balancing trees (AVL, Red-Black) ya B-trees (databases) use karte hain.

**BST ki superpower:** **Inorder traversal = sorted order!** (Left → Root → Right = chhota → beech → bada) 🎁

**3 classic problems:**

| Problem | Trick |
|---|---|
| **#98 Validate BST** | Sirf parent se compare **kaafi nahi**! Har node ki allowed **range (low, high)** neeche pass karo |
| **#235 LCA in BST** | Dono values node se chhoti → left jao; dono badi → right; warna **yahi split point = LCA** |
| **#230 Kth Smallest** | Inorder traversal ka k-th element |

**LCA (Lowest Common Ancestor)** = do nodes ka sabse neeche wala common "purvaj". Family tree me: tumhara aur tumhare cousin ka LCA = dadaji. 👴

**#98 ka trap** 🪤: ye tree BST **nahi** hai, jabki har parent-child pair sahi dikhta hai:
```
      5
     / \
    1   6
       / \
      3   7      ← 3 < 5, lekin 5 ke RIGHT subtree me hai! ❌
```

### 💻 Code karo

```python
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def insert(root, val):                      # BST insert
    if root is None:
        return TreeNode(val)
    if val < root.val:
        root.left = insert(root.left, val)
    else:
        root.right = insert(root.right, val)
    return root

def search(root, val):
    steps = 0
    while root:
        steps += 1
        if val == root.val:
            return True, steps
        root = root.left if val < root.val else root.right
    return False, steps

root = None
for v in [8, 3, 10, 1, 6, 14, 4, 7, 13]:
    root = insert(root, v)

def inorder(node):
    return inorder(node.left) + [node.val] + inorder(node.right) if node else []

print("Inorder (sorted!):", inorder(root))
print("search 7:", search(root, 7), "| search 5:", search(root, 5))

# LeetCode #98: Validate BST (range passing)
def is_valid_bst(node, low=float("-inf"), high=float("inf")):
    if node is None:
        return True
    if not (low < node.val < high):
        return False
    return is_valid_bst(node.left, low, node.val) and is_valid_bst(node.right, node.val, high)

trap = TreeNode(5, TreeNode(1), TreeNode(6, TreeNode(3), TreeNode(7)))
print("valid?", is_valid_bst(root), is_valid_bst(trap))

# LeetCode #235: Lowest Common Ancestor of a BST
def lca(node, p, q):
    while node:
        if p < node.val and q < node.val:
            node = node.left
        elif p > node.val and q > node.val:
            node = node.right
        else:
            return node.val                 # rasta yahan se alag hota hai
    return None

print("LCA(1, 7):", lca(root, 1, 7), "| LCA(4, 7):", lca(root, 4, 7), "| LCA(13, 14):", lca(root, 13, 14))

# LeetCode #230: Kth Smallest Element in a BST (iterative inorder, early stop)
def kth_smallest(root, k):
    stack, node = [], root
    while stack or node:
        while node:                         # left-left-left
            stack.append(node)
            node = node.left
        node = stack.pop()
        k -= 1
        if k == 0:
            return node.val
        node = node.right

print("3rd smallest:", kth_smallest(root, 3))
```

**Output:**
```
Inorder (sorted!): [1, 3, 4, 6, 7, 8, 10, 13, 14]
search 7: (True, 4) | search 5: (False, 4)
valid? True False
LCA(1, 7): 3 | LCA(4, 7): 6 | LCA(13, 14): 14
3rd smallest: 4
```

`LCA(13, 14)` = 14 kyunki 13, 14 ka hi bachcha hai, aur node khud apna ancestor gina jaata hai. ✅ Aur trap wala tree `False`, range-passing ne 3 ko pakad liya! 🪤

### 🧪 Khud karo (Mission)

- [ ] 1 se 9 tak **sorted order** me insert karo aur `max_depth` nikaalo. Kitna aaya? Ab random order me? (Balanced vs skewed ka saboot)
- [ ] `is_valid_bst` ka doosra tarika: inorder list nikaalo aur check karo ki strictly increasing hai
- [ ] **Convert Sorted Array to BST (#108):** beech wala root, left half left subtree, right half right subtree. Balanced tree guaranteed!
- [ ] 🌶️ **BST delete** likho: 3 cases (leaf, ek bachcha, do bachche → inorder successor se replace)

> 💡 **Pro tip:** Interview me BST problem pe hamesha poochho: "**Duplicates allowed hain? Tree balanced hai?**" Ye do sawal tumhe thoughtful dikhate hain aur edge cases saaf karte hain. 🎯

✅ **Day 4 done?** → `python tracker/progress.py log L2-CH08 4 "BST, validate, LCA, kth smallest"` 🔥

---

## 📅 Day 5: Diameter aur "return ek cheez, update doosri" pattern 📏

### 📖 Samjho

**Diameter of Binary Tree (#543)** = kinhi bhi do nodes ke beech ka **sabse lamba raasta** (edges me). Ye raasta root se guzre, zaroori nahi!

**Trick:** har node pe socho: "Agar sabse lamba raasta **mujhse** hoke guzre, to wo kitna lamba hoga?" = `left_height + right_height`. Saare nodes me iska max = diameter.

Lekin function ko parent ko kya **return** karna hai? Apni **height** (kyunki parent ko raasta banane ke liye height chahiye). Aur diameter ek **bahar wala variable** update karta hai.

**Pattern: "return ek cheez, update doosri"** 🔁 (tree DP ka pehla roop):
```python
best = 0
def height(node):
    nonlocal best
    if not node: return 0
    L, R = height(node.left), height(node.right)
    best = max(best, <mujhse guzarne wala jawab, L aur R se>)   # update
    return 1 + max(L, R)                                        # return (parent ke kaam ka)
```

Isi pattern se: **Binary Tree Maximum Path Sum (#124, Hard)**, **Balanced Binary Tree (#110)**, **Longest Univalue Path (#687)**. Ek pattern, kai problems! 🎯

**Trees ka problem-solving checklist** ✅:
1. Base case: khaali node ka jawab?
2. Mujhe bachchon se kya chahiye? (height? sum? valid hai ya nahi?)
3. Bachchon ke jawab se apna jawab kaise banau?
4. Parent ko kya return karu? (Kabhi-kabhi "global best" se alag hota hai!)
5. BFS chahiye (levels) ya DFS (raaste/subtrees)?

### 💻 Code karo

```python
import json

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

# LeetCode #543: Diameter of Binary Tree
def diameter(root):
    best = 0
    def height(node):
        nonlocal best
        if node is None:
            return 0
        left, right = height(node.left), height(node.right)
        best = max(best, left + right)      # 📏 mujhse guzarne wala raasta (edges)
        return 1 + max(left, right)         # ⬆️ parent ko meri height
    height(root)
    return best

#        1
#       / \
#      2   3
#     / \
#    4   5
root = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3))
print("Diameter:", diameter(root))          # 4→2→1→3 ya 5→2→1→3 = 3 edges

# Diameter jo root se nahi guzarta
lopsided = TreeNode(1, TreeNode(2, TreeNode(3, TreeNode(4)), TreeNode(5, None, TreeNode(6))))
print("Lopsided diameter:", diameter(lopsided))

# LeetCode #110: Balanced Binary Tree (same pattern, -1 = "already unbalanced")
def is_balanced(root):
    def check(node):
        if node is None:
            return 0
        left, right = check(node.left), check(node.right)
        if left == -1 or right == -1 or abs(left - right) > 1:
            return -1
        return 1 + max(left, right)
    return check(root) != -1

print("Balanced?", is_balanced(root), is_balanced(lopsided))

# Bonus: JSON bhi tree hai! Nested dict ki depth recursion se
config = {"model": {"name": "claude", "params": {"effort": "high", "tools": {"search": True}}}, "debug": False}

def dict_depth(d):
    if not isinstance(d, dict) or not d:
        return 0
    return 1 + max(dict_depth(v) for v in d.values())

print("JSON depth:", dict_depth(config))
print(json.dumps(config["model"]["params"]))
```

**Output:**
```
Diameter: 3
Lopsided diameter: 4
Balanced? True False
JSON depth: 4
{"effort": "high", "tools": {"search": true}}
```

`lopsided` ka diameter 4 hai (raasta 4→3→2→5→6, yaani 4 edges), aur ye raasta **root (1) se nahi guzarta**! Isliye har node pe check karna zaroori tha, sirf root pe nahi. 🎯

### 🧪 Khud karo (Mission)

- [ ] `lopsided` tree ko kaagaz pe draw karo aur diameter wala raasta dhundho
- [ ] **Binary Tree Maximum Path Sum (#124, Hard):** same pattern! Har node pe `node.val + max(0, L) + max(0, R)` se best update, parent ko `node.val + max(0, L, R)` return
- [ ] **Serialize/Deserialize (#297):** tree ko preorder list (None ke saath) me badlo aur wapas banao. (Databases aur ML model files yahi karte hain!)
- [ ] 🌶️ Ek **folder tree printer** banao jo `tree` command jaisa output de (`├──`, `└──`). DFS + depth ke hisaab se indentation 🌳

> 💡 **Pro tip:** Jab tree problem me "**path**" ya "**raasta**" shabd aaye, socho: "kya ye raasta kisi node pe 'mud' sakta hai (left se aake right jaaye)?" Agar haan, to "return ek, update doosra" pattern lagega. 🧠

✅ **Day 5 done?** → `python tracker/progress.py log L2-CH08 5 "diameter, balanced, tree DP pattern"` 🔥

---

## 📝 Complete Revision Notes

> Recursion aur trees ek page me. 🌳

### 1. Recursion
- **Base case** (rukne ki shart) + **recursive case** (chhota problem, base ki taraf).
- **Leap of faith:** maan lo chhota call sahi hai; sirf jodne ka tarika socho.
- **Call stack:** har call ek frame; Python limit ~1000 → `RecursionError`.
- **Repeated work** (naive fib O(2ⁿ)) → `@lru_cache` memoization → O(n). DP ka trailer.

### 2. Binary tree basics
- Node: `val`, `left`, `right`. Root, leaf, depth, height, subtree.
- **Template:** `if not node: return base; L = f(left); R = f(right); return combine(L, R, node.val)`.
- #104 depth = 1 + max(L, R); #226 swap + recurse; #100 same; #101 mirror(a.left, b.right).

### 3. Traversals
- **DFS:** preorder (root-L-R), inorder (L-root-R), postorder (L-R-root). Recursion ya explicit stack.
- **BFS:** `deque`, level by level; `for _ in range(len(queue))` = ek level (#102).
- BFS → levels/shortest; DFS → paths/subtree answers.

### 4. BST
- Left subtree < node < right subtree (poore subtree pe!).
- Balanced: search/insert O(log n); skewed: O(n).
- **Inorder = sorted.**
- #98 range (low, high) pass karo; #235 LCA = jahan p, q alag disha me jaayein; #230 inorder ka k-th.

### 5. "Return ek, update doosra"
- Function parent ko height (ya kuch) return kare, aur global best update kare.
- #543 diameter: `best = max(best, L + R)`, return `1 + max(L, R)`.
- #110 balanced (−1 sentinel), #124 max path sum.

### Cheat-sheet

| Problem | Core line |
|---|---|
| Max depth | `1 + max(f(l), f(r))` |
| Invert | `node.left, node.right = f(node.right), f(node.left)` |
| Same tree | `a.val == b.val and f(a.l, b.l) and f(a.r, b.r)` |
| Symmetric | `mirror(a.left, b.right) and mirror(a.right, b.left)` |
| Level order | `deque` + `for _ in range(len(q))` |
| Validate BST | `low < val < high`, pass `(low, val)` left, `(val, high)` right |
| LCA in BST | dono chhote → left, dono bade → right, warna node |
| Kth smallest | inorder, k-th |
| Diameter | `best = max(best, L + R)`; return `1 + max(L, R)` |

### ⚠️ Common galtiyan
1. Base case bhoolna → `RecursionError`.
2. Recursive call ka return value use na karna (`invert(node.left)` likha, assign nahi kiya).
3. Validate BST me sirf parent-child compare karna.
4. Minimum depth me ek-taraf-khaali node ko leaf maan lena.
5. Level order me queue ka size loop ke **andar** padhna (levels mix ho jaate hain).
6. Diameter sirf root pe check karna.
7. Skewed BST ko O(log n) maan lena.

### 🔑 Yaad rakhne wali 5 baatein
1. Recursion = base case + chhota problem + leap of faith.
2. Har subtree khud ek tree hai → tree problems recursion me natural.
3. DFS (pre/in/post) stack se, BFS queue se.
4. BST ka inorder sorted hota hai; validate ke liye range pass karo.
5. "Return height, update best" pattern = diameter, balanced, max path sum.

---

## 🧠 Quiz Time

**Q1.** Iska output kya hoga?
```python
def f(n):
    if n == 0:
        return 0
    return n + f(n - 1)
print(f(4))
```
<details><summary>Answer dekho 👀</summary>

`10` (4 + 3 + 2 + 1 + 0).
</details>

**Q2.** Tree `[1, 2, 3, 4, 5]` (level order) ka preorder, inorder, postorder kya hai?
<details><summary>Answer dekho 👀</summary>

Ye wahi tree hai (1 root, 2-3 bachche, 4-5 node 2 ke bachche). Preorder `1 2 4 5 3`, inorder `4 2 5 1 3`, postorder `4 5 2 3 1`.
</details>

**Q3.** BST me inorder traversal kya deta hai aur kyun?
<details><summary>Answer dekho 👀</summary>

**Sorted (increasing) order.** Inorder = left (sab chhote) → node → right (sab bade), aur ye har subtree pe recursively hota hai.
</details>

**Q4.** 🐛 Bug dhundho:
```python
def invert(node):
    if node is None:
        return None
    invert(node.left)
    invert(node.right)
    node.left = node.right
    node.right = node.left
    return node
```
<details><summary>Answer dekho 👀</summary>

Swap galat hai: `node.left = node.right` ke baad purana left kho gaya, aur `node.right = node.left` same value wapas de raha hai (dono right ban gaye). Fix: `node.left, node.right = node.right, node.left` (tuple swap).
</details>

**Q5.** `fib_naive(30)` me kitne calls honge, lagbhag? Memo ke saath?
<details><summary>Answer dekho 👀</summary>

Naive: ~27 lakh (2.7 million) calls (exponential, ~O(1.6ⁿ)). Memo: sirf **31** unique calls (0 se 30).
</details>

**Q6.** Level order traversal ke liye kaunsa data structure aur kyun?
<details><summary>Answer dekho 👀</summary>

**Queue** (`deque`), kyunki FIFO se pehle aane wale (upar ke level ke) nodes pehle process hote hain. Stack use karo to DFS ban jaayega.
</details>

**Q7.** Sorted order (1, 2, 3, ..., n) me BST me insert karne se search ka Big-O kya ho jaata hai?
<details><summary>Answer dekho 👀</summary>

**O(n).** Tree ek taraf jhuk ke linked list jaisa ban jaata hai (height = n). Balanced trees (AVL/Red-Black) ya random order ise O(log n) rakhte hain.
</details>

---

## 👾 Boss Fight: "Tree House": DSA Armory Level 4 🏠🌳

**Mission:** `projects/dsa/` me trees ka poora set + ek asli-duniya ka tool: **folder tree analyzer** jo tumhare kisi bhi folder ka tree, size aur depth dikhaye.

**Steps:**
1. Files:
   ```
   projects/dsa/
   ├── trees.py            # TreeNode, build_tree, to_level_list + 9 problems
   ├── recursion.py        # factorial, power (fast), flatten, fib memo
   ├── folder_tree.py      # mini tool (neeche)
   └── tests/test_trees.py
   ```
2. **9 problems:** #104, #226, #100, #101, #102, #98, #235, #230, #543. Har ek ke docstring me pattern + Big-O.
3. **Tests:** khaali tree, single node, skewed tree, BST trap case, diameter jo root se na guzre.
4. **`folder_tree.py`** (CLI, argparse):
   - `python folder_tree.py <path> --max-depth 3`
   - `tree` command jaisa output (`├──`, `└──`), har folder ke aage total size (KB/MB)
   - Sabse bada folder aur sabse gehra raasta print kare
   - Kaunse traversals use hue, README me likho (size = postorder!)
5. Kam se kam 6 problems LeetCode pe submit; `PATTERNS.md` me tree templates (DFS, BFS, BST range, return-update) jodo.

**Done ki pehchaan (acceptance criteria):**
- [ ] 9 problems + recursion helpers, sab tests green
- [ ] Validate BST trap case test me
- [ ] `folder_tree.py` kisi asli folder pe chalta hai, `--max-depth` respect karta hai
- [ ] Hidden/permission-denied folders pe crash nahi (try/except)
- [ ] README me problem table + `folder_tree` ka sample output

**🌶️ Bonus:** **Serialize and Deserialize Binary Tree (#297, Hard)** aur **Binary Tree Maximum Path Sum (#124, Hard)**. Do Hard problems = interview me bada confidence! 🌶️🌶️

> Commit karo: `git add projects/dsa && git commit -m "Boss fight: tree house (trees + recursion)" && git push`

---

## 💼 Interview Corner

### Problem table

| # | Problem | Level | Pattern | Approach (1 line) | Time / Space |
|---|---|---|---|---|---|
| 104 | Maximum Depth of Binary Tree | Easy | DFS | 1 + max(L, R) | O(n) / O(h) |
| 226 | Invert Binary Tree | Easy | DFS | Swap + recurse | O(n) / O(h) |
| 100 | Same Tree | Easy | DFS (pair) | Val + dono subtrees | O(n) / O(h) |
| 101 | Symmetric Tree | Easy | DFS mirror | a.left ↔ b.right | O(n) / O(h) |
| 102 | Binary Tree Level Order Traversal | Medium | BFS | Queue size = level | O(n) / O(w) |
| 98 | Validate Binary Search Tree | Medium | DFS + range | (low, high) pass | O(n) / O(h) |
| 235 | Lowest Common Ancestor of a BST | Medium | BST walk | Split point | O(h) / O(1) |
| 230 | Kth Smallest Element in a BST | Medium | Inorder | Iterative, early stop | O(h + k) / O(h) |
| 543 | Diameter of Binary Tree | Easy | Return-update | best = L + R | O(n) / O(h) |

(h = tree ki height, w = sabse chauda level)

### Poora solution: LCA of a Binary Tree (#236, BST nahi!), follow-up favourite

```python
def lowest_common_ancestor(root, p, q):
    """Normal binary tree: values ka order kaam nahi aata, dono taraf dhundho."""
    if root is None or root is p or root is q:
        return root
    left = lowest_common_ancestor(root.left, p, q)
    right = lowest_common_ancestor(root.right, p, q)
    if left and right:          # ek left me mila, ek right me → main hi LCA
        return root
    return left or right        # jo mila wahi upar bhejo
```

**Bolke samjhao:** "Har node apne subtree me p ya q dhundhta hai. Agar dono taraf kuch mila, to yahi split point hai. Warna jo mila wo upar bubble karo." O(n) time, O(h) space. 🎙️

### Conceptual sawal

| Sawal | Short answer |
|---|---|
| Recursion vs iteration? | Recursion trees/nested data ke liye natural aur saaf; iteration me stack overflow ka khatra nahi aur thoda tez. Har recursion explicit stack se iterative ban sakti hai. |
| Tail recursion Python me optimize hoti hai? | Nahi. Python tail-call optimization nahi karta; gehri recursion ko loop me badlo. |
| DFS vs BFS space? | DFS O(h) (height), BFS O(w) (sabse chauda level). Balanced tree me w ~ n/2, to BFS zyada memory le sakta hai. |
| BST vs hashmap? | Hashmap: O(1) average lookup, koi order nahi. Balanced BST: O(log n), lekin sorted order, range queries, min/max, floor/ceiling. |
| Database index tree kyun? | B-tree/B+tree: balanced, ek node me bahut keys (disk pages ke liye), range queries (`BETWEEN`) aur sorted scans efficient. |

---

## 🌍 Real Duniya me

- **Decision trees & Random Forests (L2-CH03):** Har prediction root se leaf tak ek DFS raasta hai! "distance > 5? → weather == storm? → LATE." 🌳
- **JSON, HTML, ASTs:** LLM ka structured output (JSON), web pages (DOM tree), aur Python code khud (Abstract Syntax Tree, `ast` module). Code-analysis tools aur linters (ruff!) trees pe chalte hain.
- **Hierarchical RAG (L4-CH10):** Lambe documents ko tree me tod ke (chapter → section → paragraph) summarize/search karte hain (jaise RAPTOR jaisi techniques).
- **File systems:** `find`, `du`, VS Code explorer, `git` ke tree objects: sab recursion/traversal.
- **Agent planning (L3-CH06):** "Tree of Thoughts" jaise approaches reasoning ko tree ki tarah explore karte hain (BFS/DFS over ideas). 🤖

---

## 📚 Free Resources

- **NeetCode Roadmap** (Trees section): https://neetcode.io/roadmap
- **VisuAlgo: BST aur traversals ka animation:** https://visualgo.net/en/bst
- **CS50x Week 3 (recursion) aur Week 5 (trees):** https://cs50.harvard.edu/x/
- **Python `functools.lru_cache` docs:** https://docs.python.org/3/library/functools.html#functools.lru_cache
- **"Think Like a Programmer"** jaisi books paid hain; free me **MIT 6.006 (OpenCourseWare)** lectures on BSTs: https://ocw.mit.edu (6.006 search karein)
- **Abdul Bari: Recursion, Tree traversals** (YouTube search karein)

---

## ✅ Chapter Checklist

- [ ] Base case + recursive case + leap of faith
- [ ] Call stack aur `RecursionError`; memoization se naive fib fix
- [ ] Tree vocabulary (root, leaf, depth, height, subtree)
- [ ] Tree template se #104, #226, #100, #101
- [ ] Pre/in/post order (recursive + iterative) aur BFS level order (#102)
- [ ] BST rule, insert/search, balanced vs skewed
- [ ] #98 (range), #235 (split), #230 (inorder)
- [ ] "Return ek, update doosra" pattern (#543, #110)
- [ ] Boss Fight: Tree House + folder_tree tool GitHub pe

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  🌳 TREE CLIMBER  UNLOCKED!  🎉
   +200 XP  ·  Chapter L2-CH08 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L2-CH08
git add . && git commit -m "Complete L2-CH08: DSA 4 Trees aur Recursion" && git push
```

## ⏭️ Agle Chapter me...

DSA ka break! 🧘 Ab wapas AI ki duniya me. Computer sirf numbers samajhta hai, lekin tum use **words** dete ho. To "chai" ko number kaise banaye? Aur "chai" aur "coffee" ke numbers "chai" aur "cricket" se zyada **kareeb** kaise hon? 🤔 Agle chapter me **tokens** aur **embeddings** ka jaadu, wahi cheez jis pe har LLM aur har RAG system khada hai!

👉 [L2-CH09: Tokens aur Embeddings](ch09-tokens-aur-embeddings.md)
