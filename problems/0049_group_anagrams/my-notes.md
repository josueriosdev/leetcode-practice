# 49. Group Anagrams

## 2026-12-10

**How I read the problem:** Pretty simple. Group the words that are anagrams
of each other, and return the groups in any order.

**My approach:** Use a default dictionary to keep it simple. Loop through
every word in `strs`. For each word, build a key: a list of 26 counts, one
per letter. Loop through each character, use `ord` to find its slot, and add
one, which makes a frequency table. Turn that list into a tuple so it can be a
dictionary key, then append the word to that key. At the end, return the
dictionary's values as a list, which is the format the question asks for.

**What I used:** `defaultdict(list)` so I can append right away without
creating the list first, a 26-slot count list as the key, `ord(char) -
ord('a')` to get the index, and `tuple` to make the key usable in the
dictionary.

**Time and space:** Time is O(n · c), where n is the number of words and c is
the number of characters in each word. Space is O(n · c). The values hold
all n words, and each word has up to c characters. The keys are the different
letter-count combinations: at most n of them, each 26 slots, so O(n).

**Where I got stuck:** I first said space was O(n) for the number of groups.
I forgot that the dictionary also stores every word, and each word takes c
space.

**Questions I asked:**
- What does `ord` give back? It gives the character's code number (`'a'` is
  97). So `ord(char) - ord('a')` turns `'a'` through `'z'` into 0 through 25.
