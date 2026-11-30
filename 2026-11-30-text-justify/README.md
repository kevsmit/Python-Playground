# Text Justify

Lines up text so both the left and right edges are straight,
like a newspaper column. Extra spaces get spread out between
the words. The last line of each paragraph is left alone.

Blank lines split paragraphs.

## Run

    python justify.py notes.txt
    python justify.py notes.txt -w 60
    echo "some text here" | python justify.py -w 20
