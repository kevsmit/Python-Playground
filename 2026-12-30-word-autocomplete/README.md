# Word Autocomplete

Type the start of a word and get suggestions. The words are stored in a trie
(a tree of letters), and the ones used most often show up first.

## How to run

Try it with the built-in words:

```
python autocomplete.py
```

Look up one prefix:

```
python autocomplete.py app
```

Learn words from your own text file:

```
python autocomplete.py th --file notes.txt --limit 10
```
