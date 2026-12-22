# Task Order Planner

Takes a list of tasks where some have to be done before others and prints an order that works. If tasks are waiting on each other in a loop, it tells you which ones are stuck.

## Run

    python task_order.py

Or use your own file:

    python task_order.py tasks.txt

Each line is a task, then a colon, then what it needs first:

    paint wall: buy paint, move couch
    move couch:
