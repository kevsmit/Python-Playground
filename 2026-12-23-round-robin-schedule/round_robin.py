import sys

TEAMS = ["Hawks", "Bears", "Sharks", "Wolves", "Foxes"]


def make_schedule(teams):
    """Return a list of rounds. Each round is a list of (team, team) pairs."""
    teams = list(teams)
    # with an odd number of teams, someone sits out each round
    if len(teams) % 2:
        teams.append(None)

    rounds = []
    half = len(teams) // 2
    for _ in range(len(teams) - 1):
        # first plays last, second plays second to last, and so on
        rounds.append([(teams[i], teams[-1 - i]) for i in range(half)])
        # keep the first team in place and rotate everyone else
        teams = [teams[0], teams[-1]] + teams[1:-1]
    return rounds


def main():
    teams = sys.argv[1:] or TEAMS
    if len(teams) < 2:
        print("Need at least 2 teams.")
        sys.exit(1)
    if len(set(teams)) != len(teams):
        print("Team names have to be different.")
        sys.exit(1)

    for number, games in enumerate(make_schedule(teams), start=1):
        print(f"Round {number}")
        resting = None
        for a, b in games:
            if a is None or b is None:
                resting = a or b
            else:
                print(f"  {a} vs {b}")
        if resting:
            print(f"  ({resting} sits out)")
        print()


if __name__ == "__main__":
    main()
