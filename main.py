# The Self-Checkout Is Judging You — make.fun entry
# One line: a judgmental self-checkout machine remarks on the basket.
import os

LINE = "Six frozen pizzas and one salad. The salad is doing a lot of heavy lifting here."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
