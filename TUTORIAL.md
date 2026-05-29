# KindleMD Tutorial

## Step 1: Locate Your Kindle Clippings
1. Connect your Kindle to your computer via USB.
2. Navigate to the `documents` folder.
3. Copy `My Clippings.txt` to your computer.

## Step 2: Install KindleMD
```bash
git clone https://github.com/femirins/kindlemd.git
cd kindlemd
pip install -r requirements.txt
```

## Step 3: Run KindleMD
```bash
python3 kindlemd.py ~/Downloads/My\ Clippings.txt my_highlights.md
```

## Step 4: View Your Highlights
Open `my_highlights.md` in any Markdown viewer (e.g., VS Code, Typora, Obsidian).

## Troubleshooting
- **Error: 'utf-8' codec can't decode byte**: Ensure your `My Clippings.txt` is UTF-8 encoded. Re-save it in a text editor if needed.
- **No highlights found**: Check that your clippings file is not empty and follows the Kindle format.