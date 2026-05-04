# 🔐 Tree Password Obfuscation

This Python program generates a binary directory tree in which a real text file is hidden among a large number of decoy files.

The location of the real file is determined by a password converted into its binary representation. Each bit of the password defines one level of depth in the tree.

---

## ⚙️ How it works

1. The user provides a password.
2. The password is converted into a binary string.
3. A full binary tree is generated:

   * Each level corresponds to a bit (0 or 1).
   * Every possible path is explored.
4. For each path:

   * If it matches the password → the real file is copied.
   * Otherwise → a fake text file is generated (using lorem ipsum).

👉 The total number of directories created is:

```bash
2^n
```

where `n` is the number of bits in the password.

---

## 📁 Generated structure

Simplified example for a short password:

```bash
tree/
├── 0/
│   ├── 0/
│   │   └── text.txt (fake)
│   └── 1/
│       └── text.txt (fake)
└── 1/
    ├── 0/
    │   └── text.txt (fake)
    └── 1/
        └── text.txt (real)
```

---

## ▶️ Usage

### Requirements

* Python 3.x
* Required libraries:

```bash
pip install tqdm lorem
```

### Run

Place the file you want to hide under the name:

```bash
text.txt
```

Then run:

```bash
python password.py
```

Enter your password when prompted.

---

## ⚠️ Important warning

This program has **exponential complexity**:

* Number of directories: `2^n`
* Number of files: `2^n`

Even with a moderately sized password, this becomes quickly **unmanageable**.

### Risks:

* Disk space exhaustion
* Severe system slowdowns
* File system fragmentation
* Overall performance degradation
* Potential system freeze or crash

👉 **Strong recommendation:**

* Use an **external storage device** (USB drive, external disk)
* Do NOT run this on your system disk
* Test only with very short passwords

---

## ⚠️ Limitations

* This is **not a cryptographic security mechanism**
* It relies purely on obfuscation (security through obscurity)
* Without idea of the hiden message, it is difficult to get it with a scan of evert text file
* The combinatorial explosion makes it impractical at scale

---

## 💡 Possible improvements

* Lazy (partial) tree generation
* Use of symbolic links instead of copies
* Compression or indirect storage
* Integration of real encryption (e.g. AES)
* Using an other text generator for fake text

---

## 📜 License

Personal project — use with caution.
