import argparse
import sys
from .core import generate_random_int

def main():
    parser = argparse.ArgumentParser(description="QRNG: Quantum Random Number Generator CLI")
    parser.add_argument("--min", type=int, default=0, help="minimum value (inclusive)")
    parser.add_argument("--max", type=int, dest="max", help="maximum value (inclusive)")
    parser.add_argument("max_positional", nargs="?", type=int, help="maximum value (inclusive) if passed positionally")

    args = parser.parse_args()
    max_val = args.max if args.max is not None else args.max_positional
    if max_val is None:
        parser.error("the following arguments are required: max")

    try:
        print(f"Initializing quantum simulator for range [{args.min}, {max_val}]...")
        result = generate_random_int(args.min, max_val)
        print("-" * 40)
        print(f"🎲your quantum random number: {result}")
        print("-" * 40)
    except Exception as e:
        print(f"error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()