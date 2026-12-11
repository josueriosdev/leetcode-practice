# Tries

[Back to the guide](README.md)

A trie, or prefix tree, stores a set of strings by sharing their common prefixes, with one character per step down the tree. Checking whether a word is stored, or whether any stored word starts with a given prefix, costs time proportional to the length of the query and not to the number of stored words. A trie also lets you find every dictionary word inside a longer text by walking the tree while you read the text.

## How it works

Each node holds a map from a character to a child node, plus a flag that says whether a word ends at this node. The root stands for the empty string. The path from the root to any node spells a prefix, and words that share a prefix share the nodes for it.

![Trie holding car, card, cat and do](images/09-tries-1.svg)

All three operations walk down from the root, one character at a time.

1. Insert follows the child for each character and creates the child if it is missing. At the last node, it sets the end flag.
2. Search follows the child for each character. If a child is missing, the word is not stored. If it reaches the end of the word, the answer is the end flag of the node it stopped on.
3. Starts with walks exactly like search. If it gets through every character, some stored word continues from there, so the answer is yes whatever the end flag says.

The end flag is what separates a word from a prefix. In the trie above, the path `c`, `a` exists because of `car` and `cat`, but nothing was inserted as `ca`.

| Query | Walk | Answer | Why |
|---|---|---|---|
| search `car` | c, a, r | True | The walk finishes on a node with the end flag set |
| search `ca` | c, a | False | The walk finishes, but `a` has no end flag |
| starts with `ca` | c, a | True | The walk finishes, which is all a prefix needs |
| search `cow` | c, then no `o` | False | The child for `o` is missing |

Storing the whole word at its end node (instead of a plain `True`) is a handy trick. When a walk reaches an end node, you can read off the word without rebuilding it from the path.

### Walking a trie while scanning a text

To find every dictionary word that appears anywhere in a text, start a trie walk at each position of the text. From start `i`, read `text[i]`, `text[i + 1]`, and so on, following one child per character. Each time you land on a node with the end flag, the characters from `i` to here form a dictionary word. Stop as soon as the next character has no child.

That early stop is where the speed comes from. A missing child means no stored word begins with the characters read so far from this start, so reading further cannot produce a match. Compared with checking each dictionary word at each position, you do all words at once and only go as far as the longest prefix that actually matches.

## Worked example

Store `car`, `card`, `cat` and `do`, then scan the text `scardo`.

![Trie walks from each start position of scardo](images/09-tries-2.svg)

| Start | Characters read | What happens | Found |
|---|---|---|---|
| 0 | s | The root has no `s` child, so stop | |
| 1 | c, a, r | `r` ends a word | `car` |
| 1 | d | `d` under `r` ends a word, so keep going | `card` |
| 1 | o | `d` has no `o` child, so stop | |
| 2 | a | The root has no `a` child, so stop | |
| 3 | r | The root has no `r` child, so stop | |
| 4 | d, o | `o` under `d` ends a word | `do` |
| 5 | o | The root has no `o` child, so stop | |

Start 1 shows why you must not stop at the first end node. After finding `car`, the node `r` still has a child, so a longer word (`card`) may follow. You only stop when a child is missing or the text runs out. If a task wants only the shortest match from each start, you would stop at the first end node instead.

## Code

```python
class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None


class Trie:
    def __init__(self, words=()):
        self.root = TrieNode()
        for w in words:
            self.insert(w)

    def insert(self, word):
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.word = word

    def _walk(self, s):
        node = self.root
        for ch in s:
            node = node.children.get(ch)
            if node is None:
                return None
        return node

    def search(self, word):
        node = self._walk(word)
        return node is not None and node.word is not None

    def starts_with(self, prefix):
        return self._walk(prefix) is not None


def words_in_text(trie, text):
    found = []
    for start in range(len(text)):
        node = trie.root
        for i in range(start, len(text)):
            node = node.children.get(text[i])
            if node is None:
                break
            if node.word is not None:
                found.append((start, node.word))
    return found
```

`words` is the dictionary, `word` and `prefix` are queries, and `text` is the string being scanned. Here `node.word` doubles as the end flag, since it is `None` unless a word ends at the node.

## Cost

| Operation | Time | Space | Why |
|---|---|---|---|
| Insert a word of length L | O(L) | O(L) new nodes at most | One step per character, creating a node only when missing |
| Search or starts with, length L | O(L) | O(1) | One dictionary lookup per character |
| Build from words with total length T | O(T) | O(T) | Shared prefixes make it smaller in practice |
| Scan a text of length n | O(n · M) | O(1) beyond the trie | Each start walks at most M steps, where M is the longest word |

The trie trades memory for speed. Each node is a Python object with its own dictionary, so a trie of many long, unrelated words is much larger than a plain set of the same words.

## Mistakes to watch for

- Forgetting the end flag, or setting it on every node you pass. Either way, prefixes start passing as words.
- Using `setdefault` (or any child creation) inside `search`. A failed search then adds junk nodes and later `starts_with` calls give wrong answers.
- Stopping a text scan at the first end node when longer words may continue from the same node, or the reverse when the task wants the shortest match.
- Building the matched word with `path += ch` at every step of a long walk. That copies the string each time. Store the word at its end node or keep start and end indices.
- Resetting the walk to the root only when a word is found. Each start position needs its own fresh walk from the root.

## Variations

- Count how many stored words start with a prefix by keeping a counter on each node that insert increments.
- Autocomplete by walking to the prefix node and then running a DFS below it to list every word.
- Delete a word by clearing its end flag and removing nodes that are left with no children and no end flag.
- Search with a wildcard character that matches any letter by trying every child at that position.
- A binary trie over the bits of integers, used to find the number that gives the largest XOR with a query.
- An array of 26 children instead of a dictionary when the alphabet is small and fixed.
