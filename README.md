# kindlemd

Convert Kindle `My Clippings.txt` to Markdown with one command.

![GitHub License](https://img.shields.io/github/license/femirins/kindlemd)
![GitHub last commit](https://img.shields.io/github/last-commit/femirins/kindlemd)

## Features
- Convert Kindle highlights and notes to Markdown.
- Group highlights by book (`--group-by-book`).
- Exclude notes (`--exclude-notes`).
- Minimal dependencies (`click`).

## Installation
```bash
pip install click
curl -sSL https://raw.githubusercontent.com/femirins/kindlemd/main/kindlemd.py -o /usr/local/bin/kindlemd
chmod +x /usr/local/bin/kindlemd
```

## Usage
```bash
# Basic conversion
kindlemd My\ Clippings.txt --output highlights.md

# Group by book and exclude notes
kindlemd My\ Clippings.txt --group-by-book --exclude-notes --output highlights.md
```

## Example
### Input (`My Clippings.txt`)
```text
The Innovators: How a Group of Hackers, Geniuses, and Geeks Created the Digital Revolution (Walter Isaacson)
- Your Highlight on page 123 | Location 1842-1843 | Added on Friday, May 1, 2026 10:00:00 AM

The computer and the Internet are among the most important inventions of our era, but few people know who created them.
==========
```

### Output (`highlights.md`)
```markdown
- The computer and the Internet are among the most important inventions of our era, but few people know who created them. (Page 123, Location 1842-1843)
```

## Technical Architecture
- **Parser**: Uses regex to split Kindle's `==========` separators and extract metadata (book title, page, location, note/highlight).
- **Output**: Generates Markdown with optional grouping and note exclusion.
- **Dependencies**: `click` (CLI), `pathlib` (file handling).

## Limitations
- Only supports Kindle's default `My Clippings.txt` format.
- Does not handle non-English characters in metadata (e.g., page numbers).

## License
MIT