import json
import os
import re
import statistics
import sys

def load(run_dir, persona, name):
    path = f"{run_dir}/personas/{persona}/bootstrap_memory/{name}"
    with open(path, encoding="utf-8") as f:
        return json.load(f)

def clock(minutes):
    return f"{minutes // 60 % 24:02d}:{minutes % 60:02d}"

def print_plan(run_dir, persona):
    scratch = load(run_dir, persona, "scratch.json")
    print(f"\n=== {persona} ===\n")

    print("Day goals:")
    for goal in scratch["daily_req"]:
        print(f"  - {goal}")

    print("\nHourly plan:")
    start = 0
    for activity, length in scratch["f_daily_schedule_hourly_org"]:
        print(f"  {clock(start)}-{clock(start + length)} ({length:>3} min)  {activity}")
        start += length

    print("\nSub-tasks:")
    start = 0
    for activity, length in scratch["f_daily_schedule"]:
        m = re.match(r"^(.*) \((.*)\)$", activity)
        if m:
            text = m.group(2)
        elif length >= 60:
            text = f"{activity}  [not decomposed: the run stopped first]"
        else:
            text = activity
        print(f"  {clock(start)}-{clock(start + length)} ({length:>3} min)  {text}")
        start += length


def print_downstream(run_dir):
    print("\n=== Downstream effects ===\n")
    print(f"{'Agent':<20} {'memories':>9} {'conversations':>14} {'utterances':>11} "
          f"{'thoughts':>9} {'mean valence':>13} {'SD':>6}")
    for persona in sorted(os.listdir(f"{run_dir}/personas")):
        nodes = list(load(run_dir, persona, "associative_memory/nodes.json").values())
        chats = [n for n in nodes if n.get("type") == "chat"]
        valence = [n["valence"] for n in nodes if n.get("valence") is not None]
        print(f"{persona:<20} {len(nodes):>9} {len(chats):>14} "
              f"{sum(len(n.get('filling') or []) for n in chats):>11} "
              f"{sum(n.get('type') == 'thought' for n in nodes):>9} "
              f"{statistics.mean(valence):>+13.2f} {statistics.stdev(valence):>6.2f}")


def main():
    run_dir = sys.argv[1]
    wanted = sys.argv[2:] or sorted(os.listdir(f"{run_dir}/personas"))
    for persona in wanted:
        print_plan(run_dir, persona)
    print_downstream(run_dir)


if __name__ == "__main__":
    main()
