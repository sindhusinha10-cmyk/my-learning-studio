import glob
import os

def main():
    files = glob.glob("**/*.html", recursive=True)
    updated = 0
    total_stripped = 0
    target = 'class="sr-only visual-twin" aria-hidden="true"'
    replacement = 'class="sr-only visual-twin"'

    for f in files:
        if not os.path.isfile(f):
            continue
        with open(f, "r", encoding="utf-8") as fp:
            content = fp.read()
        if target in content:
            count = content.count(target)
            content = content.replace(target, replacement)
            with open(f, "w", encoding="utf-8") as fp:
                fp.write(content)
            updated += 1
            total_stripped += count
            print(f"Stripped {count} in {f}")

    print(f"Done. Stripped {total_stripped} occurrences across {updated} files.")

if __name__ == "__main__":
    main()

