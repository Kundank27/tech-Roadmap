# 🏗️ L1-CH06: OOP: Classes aur Objects

> ⏱️ **Time:** 5 din (2 ghante/din) · 🏅 **Badge:** 🏗️ Class Architect · ⭐ **XP:** 5 × 20 + 100 = 200
> 🎯 **Is chapter ke baad tum kar paoge:** Apni khud ki types (classes) banana, inheritance/composition se code reuse karna, `@property` aur `@dataclass` se saaf models likhna, aur FastAPI/PyTorch/LangChain jaise class-based frameworks ka code padh paana.
> 📌 **Pehle ye aana chahiye:** [L1-CH04: Functions aur Modules](ch04-functions-aur-modules.md), [L1-CH05: Strings Files JSON aur Errors](ch05-strings-files-json-errors.md)

---

## 🎬 Kahani: Builder ka naksha aur 100 flats 🏢

Ek builder ko society me 100 flats banane hain. Kya wo har flat ke liye naya design banayega? Nahi! 😄

Wo ek **naksha (blueprint)** banata hai: 2 bedroom, 1 kitchen, balcony, ye switch board, ye pipe line. Phir usi naksha se 100 flats ban jaate hain.

Har flat ka **apna** data hai: flat number, owner ka naam, deewar ka rang. Lekin **kaam** sabka same hai: light jalao, paani chalao, darwaza lock karo.

Programming me:
- **Naksha** = **class** 📐
- **Asli flat** = **object** (ya instance) 🏠
- Flat ka data (owner, rang) = **attributes**
- Flat ke kaam (lock karo, light jalao) = **methods**

Ch05 ke expense tracker me tum `expense["amount"]` likh rahe the. Ek spelling galat, aur bug. Aaj se tum `Expense` naam ki apni **khud ki type** banaoge, jo apna data bhi sambhalegi aur apni galtiyan bhi khud pakdegi.

Aur ek raaz: FastAPI ka `BaseModel`, PyTorch ka `nn.Module`, LangChain ke chains, sab **classes** hain. Ye chapter samajh liya, to unka code padhna aasaan ho jayega. Is chapter me hum yahi seekhenge. 🚀

---

## 📅 Day 1: Class, Object, `__init__` aur `self` 🧱

### 📖 Samjho

**Class** = blueprint. **Object** = us blueprint se bani asli cheez. Ek class se jitne chaaho objects bana lo.

```python
class Student:                       # blueprint
    def __init__(self, name, marks): # naya object bante hi chalta hai
        self.name = name             # object ka data
        self.marks = marks

    def report(self):                # object ka kaam (method)
        return f"{self.name}: {self.marks}"

s1 = Student("Aarav", 88)            # object 1
s2 = Student("Priya", 95)            # object 2
```

**`__init__`** = constructor (banane wala). Object bante hi **apne aap** chalta hai. Flat ki chaabi milte hi naam ki plate lagana jaisa. Iske do underscores ko "dunder" (double underscore) kehte hain.

**`self`** = "ye wala object". Jab tum `s1.report()` likhte ho, Python andar se `Student.report(s1)` chalata hai. Yaani `self` = `s1`. Isliye har method ka pehla parameter `self` hota hai. Tum ise pass nahi karte, Python khud karta hai.

**Do tarah ke attributes:**

| Type | Kahan likhte hain | Kiska hai | Example |
|---|---|---|---|
| **Instance attribute** | `__init__` me `self.x = ...` | Har object ka apna | `self.owner`, `self.balance` |
| **Class attribute** | Class ke andar seedha | Sab objects ka shared | `bank_name = "Desi Bank"` |

Analogy: har flat ka owner alag (instance), lekin society ka naam sabka same (class). 🏘️

### 💻 Code karo

`projects/ch06/bank.py`:

```python
class BankAccount:
    bank_name = "Desi Bank"          # class attribute: sab accounts ke liye same

    def __init__(self, owner, balance=0):
        self.owner = owner           # instance attribute: har object ka apna
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"{self.owner}: ₹{amount} jama, balance ₹{self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            print(f"{self.owner}: ❌ balance kam hai (₹{self.balance})")
            return False
        self.balance -= amount
        print(f"{self.owner}: ₹{amount} nikala, balance ₹{self.balance}")
        return True


rahul = BankAccount("Rahul", 1000)
priya = BankAccount("Priya")         # balance default 0

rahul.deposit(500)
priya.deposit(200)
rahul.withdraw(2000)
priya.withdraw(50)

print(rahul.balance, priya.balance)
print(rahul.bank_name, priya.bank_name, BankAccount.bank_name)
print(type(rahul).__name__, isinstance(priya, BankAccount))
```

**Output:**
```
Rahul: ₹500 jama, balance ₹1500
Priya: ₹200 jama, balance ₹200
Rahul: ❌ balance kam hai (₹1500)
Priya: ₹50 nikala, balance ₹150
1500 150
Desi Bank Desi Bank Desi Bank
BankAccount True
```

Dekha? Ek hi class, do objects, dono ka balance **alag-alag**. Rahul ke paise Priya ke account me nahi gaye. 😄

### 🐛 Bug dhundho: shared list ka bhoot 👻

```python
class Team:
    players = []                      # class attribute!

    def add(self, name):
        self.players.append(name)

india = Team()
australia = Team()
india.add("Virat")
print(australia.players)              # ['Virat'] 😱
```

`players` class attribute hai, to **dono teams ek hi list share** kar rahi hain. Virat Australia me chala gaya! Fix: list ko `__init__` me banao: `self.players = []`. Har object ki apni list. ✅ (Ch04 ka "mutable default" wala bhoot yaad hai? Ye uska cousin hai.)

### 🧪 Khud karo (Mission)

- [ ] `Rectangle` class banao: `__init__(length, width)`, methods `area()`, `perimeter()`, `is_square()`. 3 objects banao aur sab print karo
- [ ] `BankAccount` me `transfer(self, other, amount)` method jodo jo apne account se nikaal ke `other` me daale. Balance kam ho to transfer na ho
- [ ] `BankAccount` me `history` list rakho (instance attribute!). Har deposit/withdraw pe entry jode. `print_statement()` method banao
- [ ] 🌶️ Class attribute `count = 0` rakho jo har naya account banne pe badhe (`BankAccount.count += 1` in `__init__`). 3 accounts banao, `BankAccount.count` print karo

> 💡 **Pro tip:** Class ka naam **PascalCase** me (`BankAccount`, `ExpenseTracker`), functions aur variables **snake_case** me (`deposit`, `total_amount`). Ye PEP 8 (Python ka style guide) ka rule hai, aur code review me sabse pehle yahi dekha jaata hai.

✅ **Day 1 done?** → `python tracker/progress.py log L1-CH06 1 "class object init self"` 🔥

---

## 📅 Day 2: Inheritance aur `super()`: baap ka maal, beta bhi use kare 👨‍👦

### 📖 Samjho

**Inheritance** = ek class doosri class ki saari cheezein (attributes + methods) le leti hai, aur apni nayi cheezein jod sakti hai.

Company me socho: har **Employee** ka naam aur salary hai. **Manager** bhi employee hai (IS-A relationship), bas uske paas team bhi hai aur bonus bhi. Manager ke liye sab kuch dobara likhne ki zaroorat nahi.

```python
class Manager(Employee):   # Manager, Employee se inherit karta hai
    ...
```

- **Parent / base / super class:** `Employee`
- **Child / derived / sub class:** `Manager`

**Method overriding** = child class parent ka method apne tareeke se dobara likh de. Python pehle child me dhundhta hai, nahi mila to parent me.

**`super()`** = parent class ko bulao. Sabse common use: child ke `__init__` me parent ka `__init__` chalana, taaki common setup dobara na likhna pade.

```python
def __init__(self, name, salary, team_size):
    super().__init__(name, salary)   # naam aur salary parent sambhalega
    self.team_size = team_size       # ye nayi cheez
```

**MRO (Method Resolution Order)** = Python kis order me classes me method dhundhega. `ClassName.__mro__` se dekh sakte ho. Multiple inheritance (do parents) me ye important hota hai; abhi ke liye bas naam yaad rakho.

**Kab inheritance use karein?** Sirf jab **"IS-A"** sach ho: Manager IS-A Employee ✅. Car IS-A Engine ❌ (car ke paas engine hai, wo engine nahi hai. Ye Day 5 me "composition" hai).

### 💻 Code karo

`projects/ch06/company.py`:

```python
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def role(self):
        return "Employee"

    def describe(self):
        return f"{self.name} ({self.role()}) - ₹{self.salary:,}/month"

    def yearly_ctc(self):
        return self.salary * 12


class Manager(Employee):
    def __init__(self, name, salary, team_size):
        super().__init__(name, salary)      # parent ka __init__ chalao
        self.team_size = team_size

    def role(self):                         # override
        return f"Manager of {self.team_size}"

    def yearly_ctc(self):                   # override + parent ka result reuse
        base = super().yearly_ctc()
        return base + base * 0.20           # 20% bonus


class Intern(Employee):
    def role(self):                         # sirf role badla, baaki sab parent ka
        return "Intern"


staff = [Employee("Aarav", 60000), Manager("Meera", 150000, 8), Intern("Kabir", 25000)]
for person in staff:
    print(person.describe(), "| CTC:", f"₹{person.yearly_ctc():,.0f}")

m = staff[1]
print(isinstance(m, Manager), isinstance(m, Employee), issubclass(Intern, Employee))
print([cls.__name__ for cls in Manager.__mro__])
```

**Output:**
```
Aarav (Employee) - ₹60,000/month | CTC: ₹720,000
Meera (Manager of 8) - ₹150,000/month | CTC: ₹2,160,000
Kabir (Intern) - ₹25,000/month | CTC: ₹300,000
True True True
['Manager', 'Employee', 'object']
```

Magic dekho: `describe()` sirf `Employee` me likha hai, lekin wo `self.role()` bulata hai, aur Meera ke liye **Manager wala** `role()` chalta hai. Parent ka code child ka behaviour use kar raha hai! ✨

Aur `object`? Python me har class chupke se `object` se inherit karti hai. Wo sabka dada-dadi hai. 👴

### 🐛 Bug dhundho

```python
class Animal:
    def __init__(self, name):
        self.name = name

class Dog(Animal):
    def __init__(self, name, breed):
        self.breed = breed

d = Dog("Sheru", "Indie")
print(d.name)
```

`AttributeError: 'Dog' object has no attribute 'name'`. Child ne apna `__init__` likha lekin parent ka `__init__` bulaya hi nahi, to `self.name` kabhi bana hi nahi. Fix: `super().__init__(name)` pehli line me. ✅

### 🧪 Khud karo (Mission)

- [ ] `Vehicle(brand, wheels)` → `Car(brand)` (4 wheels) aur `Bike(brand)` (2 wheels). Har ek ka `honk()` alag ho (`"Pee Pee"`, `"Tring Tring"`)
- [ ] `Employee` me `Contractor(name, hourly_rate, hours)` jodo jiska `yearly_ctc()` = rate × hours × 12
- [ ] `staff` list ka **total salary budget** nikalo `sum(p.yearly_ctc() for p in staff)` se
- [ ] 🌶️ `SeniorManager(Manager)` banao jiska bonus 35% ho. `super()` chain se `Manager` ka logic reuse karo. `__mro__` print karke order samjho

> 💡 **Fun fact:** Python me `₹{x:,}` western style (`2,160,000`) commas lagata hai. Indian style (`21,60,000`, lakh/crore) ke liye alag logic likhna padta hai. Banks aur fintech apps me ye ek popular chhota interview task hai! 🇮🇳

✅ **Day 2 done?** → `python tracker/progress.py log L1-CH06 2 "inheritance aur super"` 🔥

---

## 📅 Day 3: Polymorphism, Encapsulation, `@property` 🎭

### 📖 Samjho

**Polymorphism** ("poly" = many, "morph" = roop) = ek hi method naam, alag-alag objects pe alag kaam.

Swiggy checkout socho: tum "Pay" button dabate ho. Peeche UPI ho, card ho, ya cash on delivery, button ek hi hai. Har payment method apna `pay()` jaanta hai. Checkout code ko farak nahi padta kaunsa hai. 💳📱💵

Python me ise **duck typing** bhi kehte hain: "Agar wo batakh jaisa chalta hai aur quack karta hai, to wo batakh hai." 🦆 Python type nahi dekhta, bas ye dekhta hai ki method hai ya nahi.

**Encapsulation** = data ko andar chhupa ke rakhna aur sirf controlled raaste se badalne dena. ATM machine ki tarah: tum cash vault seedha nahi chhoo sakte, sirf PIN + button se. 🏧

Python me koi asli "private" nahi hota, sirf **conventions**:

| Naam | Matlab |
|---|---|
| `self.name` | Public: koi bhi use kare |
| `self._marks` | "Protected" convention: "bhai, bahar se mat chhedo" (Python rokta nahi) |
| `self.__pin` | Name mangling: Python naam badal ke `_ClassName__pin` kar deta hai, galti se overwrite hona mushkil |

**`@property`** = method ko attribute jaisa use karo, aur value set hote waqt **validation** lagao.

```python
s.marks = 150     # dikhne me normal assignment
                  # lekin andar setter chalta hai aur ValueError deta hai ✅
```

Fayda: bahar ka code simple (`s.marks`), andar ka logic safe. Baad me validation jodni ho to bahar kuch nahi badalna padta.

**Teen tarah ke methods:**

| Method | Pehla parameter | Kab use |
|---|---|---|
| Instance method | `self` (object) | Object ke data pe kaam (90% cases) |
| `@classmethod` | `cls` (class) | **Alternate constructor**: `Student.from_csv_line("Rohit,64")` |
| `@staticmethod` | kuch nahi | Helper jo class se juda hai par object/class ka data nahi chahiye |

### 💻 Code karo

**Polymorphism** (`projects/ch06/payments.py`):

```python
class Payment:
    def pay(self, amount):
        raise NotImplementedError("Har payment method apna pay() likhe")


class UPI(Payment):
    def __init__(self, upi_id):
        self.upi_id = upi_id

    def pay(self, amount):
        return f"₹{amount} UPI se bheje {self.upi_id} ko 📱"


class Card(Payment):
    def __init__(self, last4):
        self.last4 = last4

    def pay(self, amount):
        return f"₹{amount} card **** {self.last4} se 💳"


class COD(Payment):
    def pay(self, amount):
        return f"₹{amount} delivery pe cash 💵"


def checkout(method, amount):        # ye function type nahi poochta
    print(method.pay(amount))


for method in [UPI("priya@okbank"), Card("4321"), COD()]:
    checkout(method, 499)
```

**Output:**
```
₹499 UPI se bheje priya@okbank ko 📱
₹499 card **** 4321 se 💳
₹499 delivery pe cash 💵
```

Kal "Wallet" payment aaye? Bas `class Wallet(Payment)` likho. `checkout()` ko **chhoona bhi nahi padega**. Yahi polymorphism ki taakat hai. 💪

**Encapsulation + property + classmethod + staticmethod** (`projects/ch06/student.py`):

```python
class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks          # ye line bhi setter se guzregi ✅

    @property
    def marks(self):
        return self._marks

    @marks.setter
    def marks(self, value):
        if not 0 <= value <= 100:
            raise ValueError(f"Marks 0-100 hone chahiye, mile {value}")
        self._marks = value

    @property
    def grade(self):                # computed property: () nahi lagate
        return "A" if self._marks >= 90 else "B" if self._marks >= 75 else "C"

    @classmethod
    def from_csv_line(cls, line):   # alternate constructor
        name, marks = line.split(",")
        return cls(name.strip(), int(marks))

    @staticmethod
    def is_pass(marks):             # na self chahiye na cls
        return marks >= 33


s = Student("Ananya", 92)
print(s.name, s.marks, s.grade)
s.marks = 78
print(s.marks, s.grade)
try:
    s.marks = 150
except ValueError as e:
    print("❌", e)

t = Student.from_csv_line("Rohit, 64")
print(t.name, t.marks, t.grade, Student.is_pass(t.marks))
```

**Output:**
```
Ananya 92 A
78 B
❌ Marks 0-100 hone chahiye, mile 150
Rohit 64 C True
```

### 🐛 Bug dhundho

```python
class Circle:
    def __init__(self, r):
        self.r = r

    @property
    def area(self):
        return 3.14 * self.r ** 2

c = Circle(2)
print(c.area())
```

`TypeError: 'float' object is not callable`. `@property` ke baad `area` method nahi, **value** ki tarah behave karta hai. `c.area` likho, `c.area()` nahi. ✅

### 🧪 Khud karo (Mission)

- [ ] `Shape` parent (`area()` → `NotImplementedError`) aur `Circle`, `Square`, `Triangle` children banao. Ek list ke saare shapes ka total area nikalo (polymorphism!)
- [ ] `BankAccount` me `balance` ko `@property` banao: negative set karne pe `ValueError`. Bahar se `acc.balance = -50` try karo
- [ ] `Temperature` class: `celsius` property, aur `fahrenheit` computed property (getter + setter dono, setter celsius update kare)
- [ ] 🌶️ `Student.from_dict({"name": "Riya", "marks": 81})` classmethod banao, aur ek `students.json` (Ch05!) se saare students load karke grade-wise count print karo

> 💡 **Pro tip:** Getter-setter (`get_marks()`, `set_marks()`) Java ka style hai. Python me pehle simple attribute rakho; validation ki zaroorat pade tab `@property` lagao. Bahar ka code nahi badlega. Isse "Pythonic" code kehte hain. 🐍

✅ **Day 3 done?** → `python tracker/progress.py log L1-CH06 3 "polymorphism encapsulation property"` 🔥

---

## 📅 Day 4: Dunder Methods aur `@dataclass` ✨

### 📖 Samjho

`len([1,2,3])`, `print(x)`, `a + b`, `a == b`, `for x in y`: ye sab andar se **dunder methods** bulaate hain. Apni class me ye methods likh do, to tumhare objects bhi in operators ke saath kaam karenge. Ise **operator overloading** bhi kehte hain.

| Tum likhte ho | Python bulata hai | Kya return karna hai |
|---|---|---|
| `print(obj)`, `str(obj)` | `obj.__str__()` | User-friendly text |
| `repr(obj)`, list ke andar print | `obj.__repr__()` | Developer/debug text, ideally object dobara banane jaisa |
| `len(obj)` | `obj.__len__()` | `int` |
| `a == b` | `a.__eq__(b)` | `True`/`False` |
| `a < b` | `a.__lt__(b)` | `True`/`False` (sorting ke liye) |
| `a + b` | `a.__add__(b)` | Naya object |
| `for x in obj` | `obj.__iter__()` | Iterator |
| `x in obj` | `obj.__contains__(x)` | `True`/`False` |
| `obj[i]` | `obj.__getitem__(i)` | Item |

**`__str__` vs `__repr__`:** `__str__` = dukaan ka signboard (customer ke liye sundar). `__repr__` = godown ka label (engineer ke liye exact). Sirf ek likhna ho to `__repr__` likho, kyunki `__str__` na ho to Python `__repr__` use kar leta hai.

**`@dataclass`** = data rakhne wali classes ka shortcut. Tum sirf fields likho (type hints ke saath), aur Python khud bana deta hai: `__init__`, `__repr__`, `__eq__`. 10 lines ka kaam 3 lines me. 🪄

```python
from dataclasses import dataclass

@dataclass
class Expense:
    amount: float
    category: str
    note: str = ""      # default value wale fields baad me
```

Dataclass options:
- `field(default_factory=list)`: list/dict default ke liye (shared-list bhoot se bachav).
- `__post_init__`: `__init__` ke baad validation/cleanup.
- `frozen=True`: object ban gaya to badal nahi sakta (immutable, hashable).
- `order=True`: `<`, `>` aur `sorted()` fields ke order se.
- `asdict(obj)`: object → dict (JSON me save karne ke liye perfect!).

⚠️ Type hints (`amount: float`) dataclass me **check nahi hote**. `Expense("abc", "food")` bhi ban jayega. Validation chahiye to `__post_init__` me likho, ya Pydantic use karo (FastAPI wala, Ch11 me dekha tha).

### 💻 Code karo

**Dunder methods** (`projects/ch06/playlist.py`):

```python
class Playlist:
    def __init__(self, name, songs=None):
        self.name = name
        self.songs = list(songs or [])

    def __str__(self):                       # print() ke liye, user-friendly
        return f"🎵 {self.name} ({len(self)} songs)"

    def __repr__(self):                      # developer ke liye, debugging
        return f"Playlist(name={self.name!r}, songs={self.songs!r})"

    def __len__(self):
        return len(self.songs)

    def __eq__(self, other):
        if not isinstance(other, Playlist):
            return NotImplemented
        return self.songs == other.songs

    def __add__(self, other):
        return Playlist(f"{self.name} + {other.name}", self.songs + other.songs)

    def __iter__(self):
        return iter(self.songs)

    def __contains__(self, song):
        return song in self.songs


gym = Playlist("Gym", ["Zinda", "Sultan"])
road = Playlist("Road Trip", ["Ilahi", "Safarnama"])

print(gym)
print(repr(gym))
print(len(gym), "Zinda" in gym)
mix = gym + road
print(mix)
for song in mix:
    print(" -", song)
print(gym == Playlist("Copy", ["Zinda", "Sultan"]))
print([gym])                                 # list ke andar __repr__ use hota hai
```

**Output:**
```
🎵 Gym (2 songs)
Playlist(name='Gym', songs=['Zinda', 'Sultan'])
2 True
🎵 Gym + Road Trip (4 songs)
 - Zinda
 - Sultan
 - Ilahi
 - Safarnama
True
[Playlist(name='Gym', songs=['Zinda', 'Sultan'])]
```

**Dataclass** (`projects/ch06/models.py`):

```python
from dataclasses import dataclass, field, asdict


@dataclass
class Expense:
    amount: float
    category: str
    note: str = ""
    tags: list[str] = field(default_factory=list)   # ⚠️ list ke liye default_factory

    def __post_init__(self):                         # validation + cleanup
        if self.amount <= 0:
            raise ValueError("amount positive hona chahiye")
        self.category = self.category.lower()


e1 = Expense(120, "FOOD", "Vada pav")
e2 = Expense(120, "food", "Vada pav")
print(e1)
print(e1 == e2)
print(asdict(e1))


@dataclass(frozen=True, order=True)
class Point:
    x: int
    y: int


p = Point(2, 3)
print(sorted([Point(5, 1), p, Point(2, 1)]))
try:
    p.x = 10
except Exception as err:
    print(type(err).__name__)
```

**Output:**
```
Expense(amount=120, category='food', note='Vada pav', tags=[])
True
{'amount': 120, 'category': 'food', 'note': 'Vada pav', 'tags': []}
[Point(x=2, y=1), Point(x=2, y=3), Point(x=5, y=1)]
FrozenInstanceError
```

`__init__`, `__repr__`, `__eq__` ek bhi line nahi likhi, phir bhi sab chal gaya. 😎 Aur `order=True` ne pehle `x`, phir `y` se sort kiya.

### 🧪 Khud karo (Mission)

- [ ] `Money(amount)` class banao: `__add__`, `__sub__`, `__eq__`, `__lt__`, aur `__str__` jo `₹1,250.00` dikhaye. `sorted([Money(50), Money(10)])` chalna chahiye
- [ ] `Playlist` me `__getitem__` jodo taaki `gym[0]` aur `gym[-1]` chalein
- [ ] `@dataclass class Book(title, author, price, tags=[])` (default_factory ke saath). `__post_init__` me price negative ho to error. 3 books ki list ko price se sort karo (`key=lambda b: b.price`)
- [ ] 🌶️ `asdict` + `json.dump` se books ko `books.json` me save karo, phir load karke `Book(**d)` se wapas objects banao. `==` se check karo ki same hain

> 💡 **Pro tip:** Jab bhi tum sirf data dhone ke liye class bana rahe ho (API response, config, DB row), seedha `@dataclass` (ya Pydantic `BaseModel`) lo. Industry me ye roz ka kaam hai: LLM ke response ko `@dataclass`/Pydantic model me parse karna.

✅ **Day 4 done?** → `python tracker/progress.py log L1-CH06 4 "dunder methods aur dataclass"` 🔥

---

## 📅 Day 5: Composition vs Inheritance, ABC, aur Frameworks ka raaz 🧩

### 📖 Samjho

**Composition** = class ke andar doosri classes ke objects rakhna. **HAS-A** relationship.

Car **has an** engine, **has a** music system. Car engine **nahi hai**. Isliye `class Car(Engine)` galat design hai; `self.engine = Engine()` sahi hai.

| | Inheritance (IS-A) | Composition (HAS-A) |
|---|---|---|
| Example | Manager IS-A Employee | Car HAS-A Engine |
| Code | `class Manager(Employee)` | `self.engine = Engine()` |
| Coupling | Tight: parent badla to child pe asar | Loose: parts badal sakte ho |
| Flexibility | Compile-time jaisa fix | Runtime pe part swap karo (petrol → EV engine) |
| Rule of thumb | Gehri hierarchy (4-5 levels) se bacho | **Pehle composition socho** |

Industry ka famous mantra: **"Favor composition over inheritance."** Matlab default composition, inheritance tab jab IS-A ekdum saaf ho.

**Abstract Base Class (ABC)** = ek "contract" class jiska khud ka object nahi ban sakta. Wo bolti hai: "mujhse inherit karne wale ko ye methods **zaroor** likhne honge."

```python
from abc import ABC, abstractmethod

class LLMProvider(ABC):
    @abstractmethod
    def generate(self, prompt: str) -> str: ...
```

Agar child `generate` likhna bhool gaya, to uska object banate hi `TypeError`. Bug production me nahi, turant pakda gaya. 🎯 Ye pattern tum Ch17 me apne chatbot me use karoge (Claude/OpenAI/Gemini, ek hi interface).

**Frameworks class-based kyun hain?**

| Framework | Tum kya karte ho | Framework kya karta hai |
|---|---|---|
| **Pydantic / FastAPI** | `class Item(BaseModel)` me fields likho | Validation, JSON convert, API docs |
| **PyTorch** | `class Net(nn.Module)` me `__init__` (layers) + `forward()` likho | Gradients, GPU, parameters track, save/load |
| **LangChain / LlamaIndex** | Unke base classes extend karo (custom retriever, tool) | Baaki pipeline me plug ho jaata hai |
| **unittest / pytest classes** | `class TestX` me test methods | Discovery aur run |

Pattern same hai: **framework ek parent class deta hai, tum sirf apna hissa override karte ho**, aur framework ka saara machinery (inheritance se) free me milta hai. Isse "Template Method" pattern bhi kehte hain.

```python
# Pydantic (Ch11 me dekha) — framework code, chalane ke liye pip install chahiye
from pydantic import BaseModel

class Item(BaseModel):
    name: str
    price: float

# PyTorch (Level 2 me aayega)
import torch.nn as nn

class TinyNet(nn.Module):
    def __init__(self):
        super().__init__()                  # yahi super() jo Day 2 me seekha!
        self.layer = nn.Linear(4, 2)

    def forward(self, x):                   # framework ise call karega
        return self.layer(x)
```

### 💻 Code karo

`projects/ch06/compose.py`:

```python
from abc import ABC, abstractmethod


class Engine:
    def start(self):
        return "Vroom 🏎️"


class MusicSystem:
    def play(self, song):
        return f"Playing {song} 🎶"


class Car:                                   # Car HAS-A Engine (composition)
    def __init__(self, model):
        self.model = model
        self.engine = Engine()
        self.music = MusicSystem()

    def drive(self):
        return f"{self.model}: {self.engine.start()} + {self.music.play('Kesariya')}"


print(Car("Nexon").drive())


class LLMProvider(ABC):                      # contract: har provider generate() dega
    @abstractmethod
    def generate(self, prompt: str) -> str: ...

    def chat(self, prompt: str) -> str:      # common code ek jagah
        answer = self.generate(prompt.strip())
        return f"[{type(self).__name__}] {answer}"


class EchoProvider(LLMProvider):
    def generate(self, prompt):
        return prompt.upper()


class ReverseProvider(LLMProvider):
    def generate(self, prompt):
        return prompt[::-1]


for bot in [EchoProvider(), ReverseProvider()]:
    print(bot.chat("  namaste duniya "))

try:
    LLMProvider()
except TypeError:
    print("❌ TypeError: abstract class ka object nahi banta")
```

**Output:**
```
Nexon: Vroom 🏎️ + Playing Kesariya 🎶
[EchoProvider] NAMASTE DUNIYA
[ReverseProvider] ayinud etsaman
❌ TypeError: abstract class ka object nahi banta
```

Ye "fake" providers abhi mazaak lag rahe hain, lekin Ch17 me `ClaudeProvider(LLMProvider)` banega jo asli AI se baat karega, aur tumhara baaki code **bina badle** chalega. Aur tests me `EchoProvider` use hoga taaki har test pe API ka paisa na lage. 💰 Ye real industry trick hai!

### 🧪 Khud karo (Mission)

- [ ] `Car` me engine swap karo: `ElectricEngine` class banao (`start()` → `"Whirr ⚡"`), aur `Car(model, engine)` constructor me engine bahar se pass karo (isko **dependency injection** kehte hain)
- [ ] `Notifier(ABC)` with abstract `send(msg)`. `EmailNotifier`, `SMSNotifier`, `WhatsAppNotifier` banao. Ek `OrderService(notifier)` class jo order place hone pe notifier ko bulaye
- [ ] Apne words me 5 IS-A aur 5 HAS-A examples likho (cricket, school, Swiggy se)
- [ ] 🌶️ Ek `Library` class (composition): andar `list[Book]` (Day 4 wala dataclass). Methods: `add`, `search(title_part)`, `__len__`, `__iter__`, `save(path)`, `load(path)` (JSON)

> 💡 **Pro tip:** Interview me "OOP ke 4 pillars" zaroor poochha jaata hai: **Encapsulation, Abstraction, Inheritance, Polymorphism**. Har ek ka ek real example (ATM, LLMProvider ABC, Manager-Employee, Payment.pay) yaad rakho. Tumhare paas ab sab hain! 🏛️

✅ **Day 5 done?** → `python tracker/progress.py log L1-CH06 5 "composition ABC frameworks"` 🔥

---

## 📝 Complete Revision Notes

> Exam ya interview se pehle sirf ye padho, poora chapter revise ho jayega. 📚

### 1. Class aur Object
- **Class:** blueprint (naksha). **Object/instance:** blueprint se bani asli cheez.
- `class Name:` → PascalCase naam.
- **`__init__(self, ...)`:** constructor, object bante hi chalta hai, attributes set karta hai.
- **`self`:** current object. `obj.method()` = `Class.method(obj)`.
- **Instance attribute** (`self.x`): har object ka apna. **Class attribute** (class body me): sab ka shared.
- ⚠️ Mutable (list/dict) class attribute = sab objects me shared bug.

### 2. Inheritance
- `class Child(Parent):` → parent ke attributes/methods mil jaate hain. **IS-A** relationship.
- **Override:** child me same naam ka method → child wala chalega.
- **`super().__init__(...)`:** parent ka setup chalao. Bhoole to parent ke attributes nahi banenge.
- `isinstance(obj, Class)`, `issubclass(A, B)`, `Class.__mro__` (lookup order). Sab `object` se inherit karte hain.

### 3. Polymorphism
- Ek interface (same method naam), alag objects pe alag behaviour. `checkout(method)` kisi bhi `Payment` pe chalta hai.
- **Duck typing:** type nahi, method ki maujoodgi dekho.

### 4. Encapsulation
- Data + methods ek jagah, aur controlled access.
- Conventions: `x` public, `_x` internal, `__x` name mangling (`_Class__x`).
- **`@property`:** getter; `@x.setter`: setter with validation. Attribute jaisa syntax (`obj.x`), andar logic.

### 5. Method types
- Instance (`self`), `@classmethod` (`cls`, alternate constructors: `from_dict`, `from_csv_line`), `@staticmethod` (helper, no self/cls).

### 6. Dunder methods
- `__str__` (users), `__repr__` (developers), `__len__`, `__eq__`, `__lt__`, `__add__`, `__iter__`, `__contains__`, `__getitem__`.
- `__eq__` me unknown type pe `return NotImplemented`.

### 7. Dataclass
- `@dataclass` → `__init__`, `__repr__`, `__eq__` auto.
- Defaults wale fields baad me. List/dict default → `field(default_factory=list)`.
- `__post_init__` = validation. `frozen=True` = immutable. `order=True` = sortable. `asdict()` = dict.
- Type hints check nahi hote (Pydantic karta hai).

### 8. Composition aur ABC
- **Composition (HAS-A):** `self.engine = Engine()`. Loose coupling. "Favor composition over inheritance."
- **ABC:** `class X(ABC)` + `@abstractmethod` → contract; abstract class ka object nahi banta, child ne method nahi likha to `TypeError`.
- **Frameworks:** parent class do, tum override karo (Pydantic `BaseModel`, PyTorch `nn.Module` + `forward`).

### 📋 Cheat-sheet

| Kaam | Code |
|---|---|
| Class banao | `class Student:` |
| Constructor | `def __init__(self, name): self.name = name` |
| Object banao | `s = Student("Aarav")` |
| Inherit | `class Topper(Student):` |
| Parent setup | `super().__init__(name)` |
| Read-only computed | `@property def grade(self): ...` |
| Validation on set | `@marks.setter def marks(self, v): ...` |
| Alternate constructor | `@classmethod def from_dict(cls, d): return cls(**d)` |
| Sundar print | `def __str__(self): ...` |
| Debug print | `def __repr__(self): ...` |
| Data class | `@dataclass class Expense: amount: float` |
| List default | `tags: list[str] = field(default_factory=list)` |
| Object → dict | `asdict(obj)` |
| Contract | `class Base(ABC): @abstractmethod def run(self): ...` |

### ⚠️ Common galtiyan
1. Method me `self` parameter bhoolna → `TypeError: takes 0 positional arguments but 1 was given`.
2. Method ke andar `name` likhna jab `self.name` chahiye tha → `NameError`.
3. Mutable class attribute (`players = []`) → sab objects me shared.
4. Child `__init__` me `super().__init__()` bhoolna.
5. `@property` ko `obj.prop()` se call karna.
6. Dataclass me default wala field bina default wale se pehle likhna → `TypeError: non-default argument follows default argument`.
7. Har cheez ke liye inheritance (Car(Engine)), jab composition chahiye tha.
8. `__eq__` likh ke `__hash__` bhoolna: Python us class ko unhashable bana deta hai (set/dict key nahi ban sakta). Dataclass me `frozen=True` isko sambhalta hai.

### 🔑 Yaad rakhne wali 5 baatein
1. Class = naksha, object = flat; `self` = "ye wala flat".
2. IS-A → inheritance; HAS-A → composition (default yahi).
3. `@property` se attribute jaisa access, andar validation.
4. Data rakhne ke liye `@dataclass` (ya Pydantic) lo; validation `__post_init__` me.
5. Frameworks = parent class + tum override karo. `super()` aur `forward()` wahi pattern hai.

---

## 🧠 Quiz Time

**Q1.** Output kya hoga?
```python
class Counter:
    total = 0
    def __init__(self):
        Counter.total += 1
        self.id = Counter.total

a, b, c = Counter(), Counter(), Counter()
print(b.id, Counter.total, a.total)
```
<details><summary>Answer dekho 👀</summary>

`2 3 3`. `b` doosra object tha (id 2). `total` class attribute hai, sab ke liye 3. `a.total` bhi class attribute padhta hai.
</details>

**Q2.** `self` kya hai aur kaun pass karta hai?
<details><summary>Answer dekho 👀</summary>

`self` us object ka reference hai jispe method call hua. `obj.method(5)` likhne pe Python khud `Class.method(obj, 5)` chalata hai, to `self` Python pass karta hai.
</details>

**Q3.** 🐛 Bug dhundho:
```python
class Dog:
    def __init__(self, name):
        self.name = name
    def bark():
        return f"{self.name} says Bhow!"
print(Dog("Tommy").bark())
```
<details><summary>Answer dekho 👀</summary>

`bark` me `self` parameter missing hai → `TypeError: Dog.bark() takes 0 positional arguments but 1 was given`. Fix: `def bark(self):`.
</details>

**Q4.** Output kya hoga?
```python
class A:
    def hi(self): return "A"
class B(A):
    def hi(self): return "B+" + super().hi()
class C(B):
    pass
print(C().hi())
```
<details><summary>Answer dekho 👀</summary>

`B+A`. `C` me `hi` nahi, to `B` ka chala; usne `super().hi()` se `A` ka bulaya.
</details>

**Q5.** `__str__` aur `__repr__` me fark? Sirf ek likhna ho to kaunsa?
<details><summary>Answer dekho 👀</summary>

`__str__` end-user ke liye sundar text (`print`). `__repr__` developer ke liye exact, unambiguous text (debugging, list ke andar). Sirf ek likhna ho to `__repr__`, kyunki `__str__` na ho to Python `__repr__` use karta hai.
</details>

**Q6.** Ye dataclass error kyun deta hai?
```python
from dataclasses import dataclass
@dataclass
class User:
    role: str = "viewer"
    name: str
```
<details><summary>Answer dekho 👀</summary>

`TypeError: non-default argument 'name' follows default argument`. Default value wale fields hamesha baad me aane chahiye (function parameters jaisa rule). `name` pehle likho.
</details>

**Q7.** Composition kab inheritance se behtar hai? Ek example do.
<details><summary>Answer dekho 👀</summary>

Jab relation HAS-A ho, ya parts badalne ki zaroorat ho. Example: `Car` me `self.engine = Engine()`; kal `ElectricEngine` lagana ho to sirf part swap karo. `Car(Engine)` galat hoga kyunki car engine nahi hai.
</details>

**Q8.** Abstract class ka object banane pe kya hota hai, aur ye feature kyun useful hai?
<details><summary>Answer dekho 👀</summary>

`TypeError` aata hai. Useful kyunki ye contract enforce karta hai: koi child class required method (jaise `generate`) likhna bhoole to galti object banate hi pakdi jaati hai, production me nahi.
</details>

---

## 👾 Boss Fight: 💸 Expense Tracker 2.0 (OOP refactor)

**Mission:** Ch05 ke functions-wale Expense Tracker ko **classes** me refactor karo. Behaviour same rahe (same commands, same JSON file), lekin code zyada saaf, safe aur test karne layak ho. Ise "refactoring" kehte hain: andar badlo, bahar se sab waisa hi. 🔧

**Folder:** `projects/expense-tracker/` (Ch05 wala hi; pehle commit kar lo taaki purana version Git me safe rahe)

**Target design:**

```python
from dataclasses import dataclass, asdict
from datetime import date
from pathlib import Path
import json

CATEGORIES = {"food", "travel", "bills", "shopping", "fun", "other"}


class InvalidExpenseError(ValueError):
    """Galat amount/category/date."""


@dataclass
class Expense:
    id: int
    amount: float
    category: str
    date: str
    note: str = ""

    def __post_init__(self):
        # TODO: amount > 0, category CATEGORIES me (lowercase karke), date ISO valid
        ...

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, d: dict) -> "Expense":
        return cls(**d)

    def __str__(self):
        return f"#{self.id:<3} {self.date}  ₹{self.amount:>9.2f}  {self.category:<9} {self.note}"


class ExpenseTracker:
    def __init__(self, path: Path):
        self.path = Path(path)
        self._expenses: list[Expense] = []
        self.load()

    def load(self): ...                        # file nahi/kharab → khaali list
    def save(self): ...
    def add(self, amount, category, note="", on=None) -> Expense: ...
    def delete(self, expense_id: int) -> bool: ...
    def filter(self, category=None, month=None) -> list[Expense]: ...   # month = "2026-12"
    def summary(self) -> dict[str, float]: ...
    def total(self) -> float: ...

    def __len__(self): return len(self._expenses)
    def __iter__(self): return iter(self._expenses)
    def __repr__(self): return f"ExpenseTracker(path={str(self.path)!r}, count={len(self)})"
```

**Steps:**
1. `models.py` me `Expense` + `InvalidExpenseError`, `tracker.py` me `ExpenseTracker`, `expense.py` (CLI) me sirf argparse + tracker ko call karna. **CLI me koi business logic nahi.**
2. `Expense.__post_init__` me saari validation. Ab galat expense **ban hi nahi sakta**.
3. `ExpenseTracker.add()` khud next id nikale, `Expense` banaye, list me jode, aur `save()` kare.
4. `summary()` category-wise total lautaye; CLI use sundar print kare.
5. Purani `expenses.json` file (Ch05 wali) bina badle load honi chahiye.
6. Ek chhota `demo.py` jo **temporary file** pe tracker banaye, 3 expenses add kare, `len(tracker)`, `for e in tracker: print(e)`, aur `summary()` dikhaye.

**Done ki pehchaan (acceptance criteria):**
- [ ] Ch05 ke saare commands bina badle chalte hain
- [ ] `Expense(0, -5, "food", "2026-12-01")` → `InvalidExpenseError`
- [ ] `len(tracker)` aur `for e in tracker` chalte hain
- [ ] `print(expense)` ek saaf line dikhata hai (`__str__`)
- [ ] CLI file (`expense.py`) 60 lines se kam, aur usme `json` import nahi (saara file kaam tracker karta hai)
- [ ] README me "v2: OOP refactor" section with class diagram (text me chalega):
  ```
  ExpenseTracker 1 ──has many──▶ * Expense
  ```

**🌶️ Bonus:**
- `Storage(ABC)` banao with `load()`/`save()`, aur `JSONStorage`, `CSVStorage` implement karo. `ExpenseTracker(storage=JSONStorage(path))` (composition + dependency injection!)
- `Budget` class: monthly limit, `tracker.check_budget()` warning de
- `Expense` me `__lt__` ya `order=True` se date-wise sorting

> Project ko `projects/expense-tracker/` me rakho, README update karo, commit + push karo.

---

## 💼 Interview Corner

| Sawal | Short answer |
|---|---|
| OOP ke 4 pillars? | **Encapsulation** (data + methods ek jagah, controlled access), **Abstraction** (sirf zaroori interface dikhao, jaise ABC), **Inheritance** (IS-A reuse), **Polymorphism** (ek interface, alag behaviour). |
| Class aur object me fark? | Class blueprint/type hai; object us class ka concrete instance jiska apna state hai. |
| `self` kya hai? Kya ye keyword hai? | Current instance ka reference. Keyword nahi, convention hai (koi aur naam bhi chalega, par kabhi mat badlo). |
| Class attribute vs instance attribute? | Class attribute sab instances me shared (class body me), instance attribute har object ka apna (`self.x`). Mutable class attributes se bacho. |
| `@classmethod` vs `@staticmethod`? | Classmethod ko `cls` milta hai (alternate constructors, subclass-aware). Staticmethod ko na `self` na `cls`, bas namespace me rakha helper. |
| Composition vs inheritance? | Inheritance = IS-A, tight coupling. Composition = HAS-A, loose coupling, runtime pe parts swap. Default composition prefer karo. |
| `__str__` vs `__repr__`? | `__str__` user-friendly; `__repr__` unambiguous developer view. `__str__` missing ho to `__repr__` use hota hai. |
| Dataclass ke fayde? Pydantic se fark? | Boilerplate (`__init__`, `__repr__`, `__eq__`) auto. Dataclass runtime type validation nahi karta; Pydantic karta hai (API/LLM output parse ke liye better). |
| Python me private variable hota hai? | Strict private nahi. `_x` convention, `__x` name mangling (`_Class__x`) jo galti se access/override rokta hai. "We're all consenting adults here." |
| MRO kya hai? | Method Resolution Order: inheritance chain me method dhundhne ka order (C3 linearization). `Class.__mro__` se dekho; multiple inheritance (diamond problem) me important. |

---

## 🌍 Real Duniya me

- **FastAPI + Pydantic:** Har request/response ek `BaseModel` class hai. LLM se aaya JSON bhi Pydantic model me validate karte hain ("structured output"), taaki galat data aage na jaaye.
- **PyTorch:** Har neural network `nn.Module` ki subclass hai. `__init__` me layers, `forward()` me calculation. Level 2 me tum exactly yahi likhoge.
- **LLM apps:** Companies ek `LLMClient`/`Provider` interface rakhti hain jiske peeche Claude, OpenAI, Gemini, ya self-hosted model ho sakta hai. Vendor badalna ho to baaki app nahi badalti. Tests me fake provider (bina API cost).
- **Design patterns:** Strategy (Payment.pay), Template Method (framework base classes), Dependency Injection (Car(engine)): ye sab tumne aaj bina naam jaane use kiye. Senior engineers inhi shabdon me baat karte hain.

---

## 📚 Free Resources

- **Python Tutorial: Classes:** https://docs.python.org/3/tutorial/classes.html
- **dataclasses docs:** https://docs.python.org/3/library/dataclasses.html
- **abc docs:** https://docs.python.org/3/library/abc.html
- **CS50P Lecture 8: Object-Oriented Programming:** https://cs50.harvard.edu/python/
- **Corey Schafer: "Python OOP Tutorials" series** (YouTube pe search karein; classes, inheritance, property decorators, dunder methods sab hai)
- **Real Python: "Object-Oriented Programming in Python"** (realpython.com pe search karein; kuch articles free hain)

---

## ✅ Chapter Checklist

- [ ] Class vs object, `__init__`, `self` apne words me samjha sakta hoon
- [ ] Instance vs class attribute aur shared-list bug samjha
- [ ] Inheritance + `super().__init__()` + method overriding
- [ ] Polymorphism (Payment example) aur duck typing
- [ ] `@property` + setter se validation
- [ ] `@classmethod` (alternate constructor) aur `@staticmethod`
- [ ] Dunder methods: `__str__`, `__repr__`, `__len__`, `__eq__`, `__add__`, `__iter__`
- [ ] `@dataclass` with `field(default_factory=...)`, `__post_init__`, `frozen`, `order`, `asdict`
- [ ] Composition vs inheritance, ABC + `@abstractmethod`
- [ ] Samajh gaya ki FastAPI/PyTorch classes kyun use karte hain
- [ ] Boss Fight (Expense Tracker 2.0) GitHub pe push

---

## 🏅 Achievement Unlocked!

```
╔══════════════════════════════════════╗
   🎉  🏗️ CLASS ARCHITECT  UNLOCKED!  🎉
   +200 XP  ·  Chapter L1-CH06 complete
╚══════════════════════════════════════╝
```

```bash
python tracker/progress.py done L1-CH06
git add . && git commit -m "Complete L1-CH06: OOP Classes aur Objects" && git push
```

## ⏭️ Agle Chapter me...

Tumhara code ab professional dikhne laga hai. 😎 Lekin ek dost ne tumhara project download kiya aur bola: "bhai, chal hi nahi raha, `ModuleNotFoundError`!" 😩 Uske laptop pe library ka alag version tha, API key code me hardcode thi, aur koi test nahi tha. Agle chapter me **pro setup**: virtual environments, `requirements.txt`, `.env` me secrets, `pytest` se tests, `ruff` se code safai, aur logging. Yani "mere laptop pe to chal raha tha" ka permanent ilaaj! 🧰

👉 [L1-CH07: Pro Python Setup](ch07-pro-python-setup.md)
