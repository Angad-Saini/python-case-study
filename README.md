# ArrayLab – NumPy Marks and Image Lab

Case Study No. 49

## About
This project uses NumPy to analyse a mark sheet and edit a small grayscale image. All the calculations use NumPy arrays, without any for or while loops.

## Features
**Mark sheet**
- Total and average marks of each student (axis=1)
- Average marks of each subject (axis=0)
- Highest mark, lowest mark and topper
- Pass/Fail (a student needs at least 40 in every subject)
- Checks for invalid marks (below 0, above 100, missing or not numbers)

**Image**
- Brighten the whole image
- Brighten only the dark pixels using a boolean mask
- Flip left to right
- Crop
- Threshold (black and white) using a boolean mask
- Shows all the images with Matplotlib subplots

**Tests**
- 21 tests: a typical, a boundary and an invalid input for each feature

## Requirements
- Python 3
- NumPy
- Matplotlib

```
pip install numpy matplotlib
```

## How to Run
Open a terminal in the project folder and run:

```
python main.py
```

The program does the following, in this order:
1. Prints the mark sheet results and the array shapes
2. Prints the edited images and their shapes
3. Runs the 21 tests and prints PASS for each one
4. Saves the images as `output.png` and opens a window with them

Close the window to end the program.

## Files
- `main.py` – the program and the tests
- `shape_log.txt` – the shape of every array at each step
- `test_report.md` – test results
- `analytical_note.md` – design choices, limitations and improvements
- `output.png` – the image output