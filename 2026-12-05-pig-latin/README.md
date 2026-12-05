# Pig Latin

Turns English into pig latin.

- Words starting with a vowel get "way" on the end (apple -> appleway)
- Otherwise the starting consonants move to the end plus "ay" (string -> ingstray)
- "qu" stays together (queen -> eenquay) and y acts like a vowel after the first letter (rhythm -> ythmrhay)

Keeps capital letters and punctuation where they were.

## Run

    python pig_latin.py Hello there, friend!
    python pig_latin.py        # type lines one at a time
