from pathlib import Path

LINE = "Indonesia: 17,000 islands, one heartbeat — surf Bali at dawn, trek volcanoes at noon, and share rendang with strangers who feel like family by sunset."

def main():
    output_dir = Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_file = output_dir / "entry.txt"
    entry_file.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote {len(LINE)} characters to {entry_file}")

if __name__ == "__main__":
    main()
