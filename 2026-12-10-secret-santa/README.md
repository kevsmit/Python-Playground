# Secret Santa

Draws names for a gift exchange. Nobody gets themselves, and you can say that certain people shouldn't get each other (like couples).

## Run

    python secret_santa.py Alice Bob Carol Dave

Or put the names in a text file:

    python secret_santa.py names.txt

In the file it's one name per line. If you write `Kevin: Sarah` then Kevin and Sarah won't draw each other. There's an example `names.txt` in here.

It just prints everyone's pick to the screen so whoever runs it sees all of them.
