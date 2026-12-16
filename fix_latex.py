# Fix the conference paper by replacing TikZ with image
import re

# Read the file
with open('conference_paper.tex', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the TikZ diagram with image inclusion
# Find and replace the entire tikzpicture block
pattern = r'\\begin{tikzpicture}\[.*?\].*?\\end{tikzpicture}'
replacement = r'\\includegraphics[width=0.48\\textwidth]{block_diagram.png}'

content = re.sub(pattern, replacement, content, flags=re.DOTALL)

# Write the fixed content
with open('conference_paper.tex', 'w', encoding='utf-8') as f:
    f.write(content)

print("Fixed conference_paper.tex - replaced TikZ with image inclusion")
