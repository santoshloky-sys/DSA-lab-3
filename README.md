[README.md](https://github.com/user-attachments/files/35855072/README.md)
# Link Prediction in Social Networks

## 1. Project Overview

This project predicts possible missing connections (links) between nodes in a social network graph.

It uses two link prediction algorithms:

- **Jaccard Coefficient:** Measures the similarity between two nodes using their common neighbors.
- **Katz Score:** Measures the number of walks between two nodes, giving shorter walks a higher weight.

The program ranks nonexistent edges and writes the top `K` predictions from each algorithm into separate text files.

## 2. Project Files

Keep these files together in the same folder:

```text
Link-Prediction-Project/
│
├── link_prediction.py
├── contact-high-school-proj-graph.txt
├── README.md
├── Jaccard.txt          # Generated when the program runs
└── Katz.txt             # Generated when the program runs
```

- `link_prediction.py` — main Python program.
- `contact-high-school-proj-graph.txt` — input graph data.
- `Jaccard.txt` — top predictions produced by the Jaccard algorithm.
- `Katz.txt` — top predictions produced by the Katz algorithm.

**Important:** The Python program expects the input data file to have the exact name `contact-high-school-proj-graph.txt` and to be in the same folder as the script.

## 3. Requirements

- Python 3 installed on your computer.
- No external Python packages are required. The program uses Python's built-in `itertools` module.

Check whether Python is installed:

```bash
python --version
```

If that command does not work on Windows, try:

```bash
py --version
```

If Python is not installed, download it from [https://www.python.org/downloads/](https://www.python.org/downloads/). During installation on Windows, select **Add Python to PATH**.

## 4. How to Run the Project on Windows

### Method 1: Using Command Prompt (CMD)

**Step 1:** Put all project files in one folder.

**Step 2:** Open that folder in File Explorer.

**Step 3:** Click the address bar, type `cmd`, and press Enter. Command Prompt will open in that folder.

**Step 4:** Run the Python program:

```bash
python link_prediction.py
```

If `python` is not recognized, use:

```bash
py link_prediction.py
```

**Step 5:** When prompted, enter the number of top predictions you want.

Example:

```text
Number of nodes: 327
Number of edges: ...
Number of nonexistent edges: ...
Enter K (number of top edges): 5
Calculating Jaccard scores...
Calculating Katz scores...
Finished. Jaccard.txt and Katz.txt have been created.
```

The edge counts depend on the input graph. The example uses `5` only to demonstrate the input.

### Method 2: Using VS Code

1. Open Visual Studio Code.
2. Select **File → Open Folder** and open your project folder.
3. Make sure all the project files listed above are in that folder.
4. Open `link_prediction.py`.
5. Open the VS Code terminal using **Terminal → New Terminal**.
6. Run:

   ```bash
   python link_prediction.py
   ```

7. Enter a value for `K` when prompted.

## 5. Output Files

After a successful run, the program creates or overwrites these two files:

### Jaccard.txt

Contains the top `K` nonexistent edges ranked by Jaccard Coefficient.

Example format:

```text
Top 5 nonexistent edges by Jaccard Coefficient
Node1 Node2 Score
276 291 0.6666666667
136 269 0.6521739130
...
```

### Katz.txt

Contains the top `K` nonexistent edges ranked by Katz Score.

Example format:

```text
Top 5 nonexistent edges by Katz Score
Node1 Node2 Score
285 303 95.3182350000
17 94 91.7403490000
...
```

The node pairs and scores shown in these examples are sample output from the supplied result files. Your output depends on the input data and selected `K`.

## 6. How the Program Works

1. Reads the graph data from `contact-high-school-proj-graph.txt`.
2. Builds an undirected graph using an adjacency list.
3. Finds all pairs of nodes that do not already have an edge.
4. Asks the user to enter `K`.
5. Calculates Jaccard scores for all missing edges.
6. Calculates Katz scores for walks of lengths 2 through 6.
7. Sorts the predictions from highest score to lowest score.
8. Saves the top `K` predictions in `Jaccard.txt` and `Katz.txt`.

### Current algorithm settings

The supplied Python code uses:

- Number of nodes: `327`
- Katz beta value: `0.1`
- Maximum Katz path length: `6`

The input data has three columns per edge: `node1 node2 weight`. The current code uses the two node IDs to build the graph; it does not use the edge weight in its calculations.

## 7. Troubleshooting

### Error: `python is not recognized`

Try:

```bash
py link_prediction.py
```

If that also fails, install Python and enable **Add Python to PATH**.

### Error: `FileNotFoundError`

Make sure `contact-high-school-proj-graph.txt` is in the same folder as `link_prediction.py`. Check that the filename is spelled exactly as shown.

### Error: `ValueError` when entering K

Enter a whole number, such as:

```text
5
```

Do not enter text or decimal values.

### Error: `K must be greater than 0`

Enter a positive integer, such as `1`, `5`, or `10`.

### Error: `K is larger than the number of nonexistent edges`

The program automatically limits `K` to the number of nonexistent edges.

## 8. Notes

- Run the command from the project folder so the input and output files are found in the expected location.
- Running the program again overwrites the previous `Jaccard.txt` and `Katz.txt` files.
- The program does not require an internet connection.
- No `pip install` command is needed.

## 9. Author

Add your name, college, department, or project team details here if required.
