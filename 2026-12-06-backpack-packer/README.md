# Backpack Packer

Figures out which items to take so you get the most value without going over a weight limit. It's the classic 0/1 knapsack problem solved with a dynamic programming table.

Each item is either taken or left behind, no halves.

## Run

    python backpack.py 15             # uses the built in camping list
    python backpack.py 6 items.csv    # use your own list

The csv is just `name, weight, value` per line. Lines starting with # are skipped.
