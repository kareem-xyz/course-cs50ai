# CS50AI Crossword Generator

This project is a **Constraint Satisfaction Problem (CSP) crossword puzzle generator** built for Harvard's CS50AI course.  
It uses backtracking search and arc consistency (AC-3) to efficiently fill crossword grids with valid words.

## Major Algorithms

- **Node Consistency:**  
  Ensures each variable's domain only contains words of the correct length.

- **Arc Consistency (AC-3):**  
  Prunes domains so that for every possible word for a variable, there is a compatible word in each neighbor's domain.

- **Backtracking Search:**  
  Recursively assigns words to variables, using heuristics and inference to reduce the search space.

- **Heuristics:**  
  - **Minimum Remaining Values (MRV):** Selects the variable with the fewest legal values left.
  - **Least Constraining Value:** Orders domain values to try those that rule out the fewest options for neighbors first.

## How to Use

1. **Prepare your files:**
   - `structure.txt`: The crossword grid, using `_` for open cells and other characters for blocked cells.
   - `words.txt`: List of words (one per line) to use in the crossword.

2. **Run the generator:**
   ```bash
   python generate.py structure.txt words.txt [output.png]
   ```
   - If you provide an output filename, the solution will be saved as an image.

3. **Output:**
   - Prints the filled crossword to the terminal.
   - Optionally saves the crossword as an image.

## File Overview

- generate.py: Main CSP solver and crossword generator.
- crossword.py: Crossword grid and variable definitions.

## Requirements

- Python 3
- [Pillow](https://python-pillow.org/) (for image output)

---

**Tip:**  
Check out the code for examples of CSP techniques like AC-3 and backtracking with inference!

---

**Usage Example:**
```bash
python generate.py structure.txt words.txt crossword.png
```

This will generate and save a crossword puzzle using your structure and word list.