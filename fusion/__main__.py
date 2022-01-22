import argparse
import json
from fusion.simulator import run_simulation


def main():
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="cmd")
    run = sub.add_parser("run")
    run.add_argument("--steps", type=int, default=100)
    run.add_argument("--noise", type=float, default=0.1)
    args = parser.parse_args()

    if args.cmd == "run":
        traj = run_simulation(args.steps, args.noise)
        print(json.dumps({"steps": len(traj), "final_pose": traj[-1]}, indent=2))


if __name__ == "__main__":
    main()
