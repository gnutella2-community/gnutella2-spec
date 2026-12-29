# The word hash of query hash tables

**Status.** Working description. The vectors are synthetic. The source claims come from reading clients at pinned commits on 23 December 2026. No run is recorded.

This page covers one function: it turns a word into a number of *n* bits, which is the index of the word in a query hash table. It covers words made of ASCII letters and digits. [Telling a hub what a node shares](query-hash-tables.md) covers the table and the packet that carries it. [Claims and evidence](../evidence.md) defines the kinds of evidence. The [source catalogue](../sources.md) lists the wiki page and the client repositories.

## The algorithm

For a word in lower case and a count of bits *n*, these steps give the result of the function in the wiki (H1) and of the inspected functions of three clients (S1 to S3):

1. Start from a 32-bit number of value zero.
2. Take the characters of the word in order. Count positions from zero. For the character at position *i*, take its ASCII code as a 32-bit number. Shift it left by 8 × (*i* mod 4) bits. Combine it into the running number by exclusive or.
3. Multiply the number by `0x4F1BBCDC` and keep the low 32 bits of the product.
4. The result is the highest *n* bits of those 32 bits, read as a number.

## Vectors

The vectors are *Synthetic*. The words were chosen for these examples. The columns give the number after step 2, the 32 bits after step 3, the count of bits *n* and the result of step 4.

| ID | Word | After step 2 | After step 3 | *n* | Result |
|---|---|---|---|---|---|
| V1 | `k` | `0x0000006B` | `0x1097EFF4` | 10 | 66 |
| V2 | `q7` | `0x00003771` | `0xE0D1A11C` | 13 | 7194 |
| V3 | `elm` | `0x006D6C65` | `0x534A52CC` | 16 | 21322 |
| V4 | `moss` | `0x73736F6D` | `0x6086CDAC` | 20 | 395372 |
| V5 | `lupin` | `0x69707502` | `0x27C805B8` | 10 | 159 |
| V6 | `osprey` | `0x72700A0A` | `0xC4B5F898` | 13 | 6294 |
| V7 | `2tangelo` | `0x010D1155` | `0x8EEC510C` | 16 | 36588 |
| V8 | `woodlark9` | `0x0F1D0E22` | `0x4EEF1D38` | 20 | 323313 |
| V9 | `quillworts` | `0x1E067169` | `0xE5E5923C` | 13 | 7356 |
| V10 | `marshmarigold` | `0x6D7C6B08` | `0x375DDAE0` | 20 | 226781 |

The [vector file](../tests/word-hash.json) holds the same values. `tools/check.py` implements the four steps and compares its results with the file and the table. That shows only that the vectors agree with the steps. No client was run on them.

## What the clients' functions compute

Each claim holds for a word made of ASCII letters and digits, at the cited commit. The functions compute a number from a string. They neither read nor write a packet. A source reading does not show that a release ran the function.

| ID | Claim | Kind and evidence |
|---|---|---|
| S1 | For a word in lower case, `qrp_hashcode` computes steps 1 to 3 and `qrp_hash` applies step 4. `qrp_hashcode` uses the characters as it gets them. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/qrp.c`, `qrp_hashcode` and `qrp_hash`, and `src/lib/hashing.h`, `GOLDEN_RATIO_31` for the multiplier. |
| S2 | `CGnuWordHash::Hash` lowers the case of each character, then computes steps 1 to 4. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `GnuWordHash.cpp`, `CGnuWordHash::Hash`. |
| S3 | `QueryHash::HashWord` lowers the case of each character, then computes steps 1 to 4. | Source. SHAREAZA, commit `82d9562582bbec055311691d4fa8d960382b7e49`, `shareaza/QueryHashWord.h`, `QueryHash::HashWord`. |

## What the wiki says

| ID | Claim | Kind and evidence |
|---|---|---|
| H1 | The wiki gives a function that takes a word and a count of bits. For a word in lower case it gives the result of steps 1 to 4. The function is the same in each cited revision. | History. WORDHASH, revisions 6 and 85162, section *Word Hashing*. That it gives this result, and that it is the same in both revisions, comes from reading them. |
| H2 | The function lowers the case of each character before it uses it. | History. WORDHASH, revisions 6 and 85162, section *Word Hashing*. |
