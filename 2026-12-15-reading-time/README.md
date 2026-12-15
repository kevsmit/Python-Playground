# Reading Time

Tells you roughly how long a piece of text takes to read. Counts the words and sentences, then works out the time at a normal reading speed (230 words per minute) and at a speaking speed (150 wpm) if you were reading it out loud.

Handy for blog posts or notes when you want the "5 min read" thing.

## Run

Check a file:

    python reading_time.py notes.txt

Use your own reading speed:

    python reading_time.py notes.txt --wpm 300

Or pipe some text in:

    echo "Some text to check." | python reading_time.py
