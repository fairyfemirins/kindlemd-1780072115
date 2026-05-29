#!/usr/bin/env python3
"""
kindlemd: Convert Kindle 'My Clippings.txt' to Markdown.
Usage:
  kindlemd [--group-by-book] [--exclude-notes] [--output OUTPUT.md] [INPUT.txt]
"""

import re
import sys
from pathlib import Path
from typing import List, Dict, Optional

import click


class KindleHighlight:
    """Represents a single Kindle highlight or note."""

    def __init__(self, book: str, content: str, page: Optional[str] = None, location: Optional[str] = None, note: bool = False):
        self.book = book.strip()
        self.content = content.strip()
        self.page = page.strip() if page else None
        self.location = location.strip() if location else None
        self.note = note

    def to_markdown(self) -> str:
        """Convert the highlight to Markdown."""
        metadata = []
        if self.page:
            metadata.append(f"Page {self.page}")
        if self.location:
            metadata.append(f"Location {self.location}")
        metadata_str = f" ({', '.join(metadata)})" if metadata else ""
        
        if self.note:
            return f"- **Note{metadata_str}**: {self.content}"
        else:
            return f"- {self.content}{metadata_str}"


def parse_clippings(file_path: Path) -> List[KindleHighlight]:
    """Parse Kindle 'My Clippings.txt' into a list of highlights."""
    with open(file_path, 'r', encoding='utf-8-sig') as f:
        content = f.read()
    
    # Split into entries (Kindle uses "==========" as separator)
    entries = re.split(r'\n=+\n', content)
    highlights = []
    
    for entry in entries:
        if not entry.strip():
            continue
        
        # Parse book title, metadata, and content
        lines = entry.split('\n')
        if len(lines) < 3:
            continue
        
        book = lines[0].strip()
        metadata = lines[1].strip()
        content = '\n'.join(lines[2:]).strip()
        
        # Extract page and location
        page = None
        location = None
        note = False
        
        if 'Your Note' in metadata:
            note = True
        
        page_match = re.search(r'page (\d+)', metadata, re.IGNORECASE)
        if page_match:
            page = page_match.group(1)
        
        location_match = re.search(r'location (\d+[-–]\d+|\d+)', metadata, re.IGNORECASE)
        if location_match:
            location = location_match.group(1)
        
        highlights.append(KindleHighlight(book, content, page, location, note))
    
    return highlights


def group_highlights(highlights: List[KindleHighlight]) -> Dict[str, List[KindleHighlight]]:
    """Group highlights by book title."""
    grouped = {}
    for highlight in highlights:
        if highlight.book not in grouped:
            grouped[highlight.book] = []
        grouped[highlight.book].append(highlight)
    return grouped


def write_markdown(highlights: List[KindleHighlight], output_path: Path, group_by_book: bool = False, exclude_notes: bool = False) -> None:
    """Write highlights to a Markdown file."""
    with open(output_path, 'w', encoding='utf-8') as f:
        if group_by_book:
            grouped = group_highlights(highlights)
            for book, book_highlights in grouped.items():
                f.write(f"# {book}\n\n")
                for highlight in book_highlights:
                    if exclude_notes and highlight.note:
                        continue
                    f.write(f"{highlight.to_markdown()}\n\n")
                f.write("---\n\n")
        else:
            for highlight in highlights:
                if exclude_notes and highlight.note:
                    continue
                f.write(f"{highlight.to_markdown()}\n\n")


@click.command()
@click.argument('input', type=click.Path(exists=True, path_type=Path), required=False)
@click.option('--group-by-book', is_flag=True, help='Group highlights by book title.')
@click.option('--exclude-notes', is_flag=True, help='Exclude notes from the output.')
@click.option('--output', type=click.Path(path_type=Path), default='output.md', help='Output Markdown file.')
def main(input: Optional[Path], group_by_book: bool, exclude_notes: bool, output: Path) -> None:
    """Convert Kindle 'My Clippings.txt' to Markdown."""
    input_path = input or Path('My Clippings.txt')
    if not input_path.exists():
        print(f"Error: Input file '{input_path}' not found.", file=sys.stderr)
        sys.exit(1)
    
    highlights = parse_clippings(input_path)
    write_markdown(highlights, output, group_by_book, exclude_notes)
    print(f"Successfully wrote {len(highlights)} highlights to '{output}'.")


if __name__ == '__main__':
    main()