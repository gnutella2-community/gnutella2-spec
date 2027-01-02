# The word hash of query hash tables

**Status.** Working description. The vectors are synthetic. The source claims come from reading clients at pinned commits on 23 and 30 December 2026. No run is recorded.

This page covers one function: it turns a word into a number of *n* bits, which is the index of the word in a query hash table. Its steps are for a string of ASCII characters. [Letters outside ASCII](#letters-outside-ascii) shows how clients extend them to other words. [Telling a hub what a node shares](query-hash-tables.md) covers the table and the packet that carries it. [Claims and evidence](../evidence.md) defines the kinds of evidence. The [source catalogue](../sources.md) lists the wiki page and the client repositories.

## The algorithm

For an ASCII string in lower case and a count of bits *n*, these steps give the result of the function in the wiki (H1). For ASCII words, the inspected functions of three clients give it too (S1 to S3):

1. Start from a 32-bit number of value zero.
2. Take the characters of the string in order. Count positions from zero. For the character at position *i*, take its ASCII code as a 32-bit number. Shift it left by 8 × (*i* mod 4) bits. Combine it into the running number by exclusive or.
3. Multiply the number by `0x4F1BBCDC` and keep the low 32 bits of the product.
4. The result is the highest *n* bits of those 32 bits, read as a number.

If the string has capitals, lower the case of each character first (H2). The hash of a file goes through the same steps as one string, with its colons ([query-hash-tables#H3](query-hash-tables.md#what-the-wiki-says)).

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

These strings have capitals. V11 gives the result of V3. V12 and V13 are the strings of a SHA-1 and of a TigerTree root.

| ID | String | After step 2 | After step 3 | *n* | Result |
|---|---|---|---|---|---|
| V11 | `Elm` | `0x006D6C65` | `0x534A52CC` | 16 | 21322 |
| V12 | `urn:sha1:IBAUEQ2EIVDEOSCJJJFUYTKOJ5IFCUST` | `0x48470A2B` | `0xA00D50F4` | 20 | 655573 |
| V13 | `urn:tree:tiger/:MBQWEY3EMVTGO2DJNJVWY3LON5YHC4TTOR2XM5Y` | `0x6143464C` | `0xDB743950` | 20 | 898883 |

The [vector file](../tests/word-hash.json) holds the same values. `tools/check.py` implements the four steps and compares its results with the file and the table. That shows only that the vectors agree with the steps. No client was run on them.

## Letters outside ASCII

Step 2 needs one byte for each character. The wiki's function lowers the case of a character and keeps its lowest 8 bits, but the section does not say in which encoding the character is (H3). The inspected clients take the bytes of a word in three forms:

| Form | What goes into step 2 | `é` (U+00E9) | Clients |
|---|---|---|---|
| UTF-16 | The lowest 8 bits of each UTF-16 unit | `E9` | Shareaza, which also replaces some letters (S4), and g2cd (S5) |
| UTF-8 | Each byte of the text in UTF-8 | `C3 A9` | Quazaa (S6) |
| no accents | The accents are removed, then as UTF-16 | `65`, the letter `e` | gtk-gnutella (S7) |

In step 2, the position *i* counts these bytes, so a letter can take more than one position.

The clients do not prepare the letters in the same way. Shareaza turns `й` into `и`. For `йога` it therefore gives the result of the form without accents, V19, and g2cd gives V17 (S4, S5).

In GnucDNA and Sharelin, such a letter is not part of a word. They take only `caf` from `café` (S8, S9).

The words in these vectors are in lower case. For the form without accents, `tools/check.py` decomposes the word into NFKD, removes the characters of the Unicode category Mn and composes the rest into NFC. gtk-gnutella has rules of its own, which keep some of these marks (S7).

| ID | Word | Form | Bytes for step 2 | *n* | Result |
|---|---|---|---|---|---|
| V14 | `café` | UTF-16 | `63 61 66 E9` | 20 | 614166 |
| V15 | `café` | UTF-8 | `63 61 66 C3 A9` | 20 | 795046 |
| V16 | `café` | no accents | `63 61 66 65` | 20 | 155414 |
| V17 | `йога` | UTF-16 | `39 3E 33 30` | 20 | 216037 |
| V18 | `йога` | UTF-8 | `D0 B9 D0 BE D0 B3 D0 B0` | 20 | 120329 |
| V19 | `йога` | no accents | `38 3E 33 30` | 20 | 940585 |

A node that looks up a word in one form can find its bit empty in a table that was filled in another form. It then does not count the word as found.

To be found by searches in each form, a node can add the word to its table in all three (*Inferred*). For an ASCII word, the three are the same. Each additional form fills at most one more bit for a string.

## What the clients' functions compute

S1 to S3 say what the functions compute for a word made of ASCII letters and digits. S4 to S9 say how clients prepare, divide or hash a text with other characters. Each claim holds at the cited commit. The functions neither read nor write a packet. A source reading does not show that a release ran the function.

| ID | Claim | Kind and evidence |
|---|---|---|
| S1 | For a word in lower case, `qrp_hashcode` computes steps 1 to 3 and `qrp_hash` applies step 4. `qrp_hashcode` uses the characters as it gets them. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/core/qrp.c`, `qrp_hashcode` and `qrp_hash`, and `src/lib/hashing.h`, `GOLDEN_RATIO_31` for the multiplier. |
| S2 | `CGnuWordHash::Hash` lowers the case of each character, then computes steps 1 to 4. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `GnuWordHash.cpp`, `CGnuWordHash::Hash`. |
| S3 | `QueryHash::HashWord` lowers the case of each character, then computes steps 1 to 4. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/QueryHashWord.h`, `QueryHash::HashWord`. |
| S4 | Shareaza lowers the case of the name of a shared file with a table of its own. The table also turns some small letters into others, such as `й` into `и`, `ё` into `е` and `ς` into `σ`. For each UTF-16 unit of a word, `QueryHash::HashWord` puts the lowest 8 bits into step 2. What this says of `QueryHash::HashWord` holds where the C function `tolower` returns a character outside ASCII as it is. | Source. SHAREAZA, commit `ecb1873ab6ee6b955890bca005778afe5f3e7cb6`, `shareaza/SharedFile.cpp`, `CLibraryFile::GetSearchName`; `shareaza/Strings.cpp`, `CLowerCaseTable::CLowerCaseTable`; `shareaza/QueryHashWord.h`, `QueryHash::HashWord`. |
| S5 | g2cd has functions that turn UTF-8 into UTF-16 and lower the case of letters, those outside ASCII included. They leave `й` as it is. For each UTF-16 unit of a word, `g2_qht_search_number_word` puts the lowest 8 bits into step 2. | Source. G2CD, commit `12ff3d2cdb607d07d9f776087d9ed7ac7bc2b041`, `lib/tchar.c`, `utf8totcs`, `tstrptolower`; `lib/tchar_tolower_be.bin` for the table; `G2QHT.c`, `g2_qht_search_number_word`. |
| S6 | Quazaa lowers the case of a word, and puts each byte of its UTF-8 form into step 2. It first brings the text of a search into the Unicode form NFKC. This holds where the C function `tolower` leaves a byte outside ASCII as it is, as in the `C` locale. | Source. QUAZAA, commit `850a70bdb58a7c1bab5182249cc77bb3739f5815`, `Quazaa/NetworkCore/queryhashtable.cpp`, `CQueryHashTable::makeKeywords`, `CQueryHashTable::addExactString`, `CQueryHashTable::hashWord`; `Quazaa/NetworkCore/query.cpp`, `CQuery::buildG2Keywords`. |
| S7 | gtk-gnutella lowers the case of a file name and removes most combining marks, such as accents. It keeps some, such as the Japanese sound marks. It starts a new word where the Unicode block changes. For each UTF-16 unit of a word, `qrp_hashcode` puts the lowest 8 bits into step 2. | Source. GTKG, commit `34547e9bc9f00f1bba140631a0ed67119b77cb93`, `src/lib/utf8.c`, `utf32_canonize`, `utf32_filter_char`, `utf32_split_blocks`; `src/core/qrp.c`, `qrp_add_file`, `qrp_hashcode`. |
| S8 | GnucDNA ends a word at a byte outside ASCII. | Source. GNUCDNA, commit `75633f57984e8dd43740a1e3f0438f084db383b7`, `GnuWordHash.cpp`, `CGnuWordHash::BreakupName`. |
| S9 | Sharelin takes from a file name the runs of three or more bytes that the C function `isalnum` accepts. In the `C` locale these are ASCII letters and digits. | Source. SHARELIN, commit `7449688bc055cf05acc747563d6a0f5448d8b166`, `src/querylang.hpp`, `ExtractKeywords`; `src/share/localqht.cpp`, `LocalQht::update`. |

## What the wiki says

| ID | Claim | Kind and evidence |
|---|---|---|
| H1 | The wiki gives a function that takes a word and a count of bits. For a word in lower case it gives the result of steps 1 to 4. The function is the same in each cited revision. | History. WORDHASH, revisions 6 and 85162, section *Word Hashing*. That it gives this result, and that it is the same in both revisions, comes from reading them. |
| H2 | The function lowers the case of each character before it uses it. | History. WORDHASH, revisions 6 and 85162, section *Word Hashing*. |
| H3 | The function keeps the lowest 8 bits of each character. The section does not name an encoding for characters outside ASCII. | History. WORDHASH, revisions 6 and 85162, section *Word Hashing*. |
