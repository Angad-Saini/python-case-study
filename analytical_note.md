# ArrayLab – Analytical Note

## 1. Design Choices

**Why NumPy and no loops?** NumPy works on the whole array at once. For example, `np.sum(marks, axis=1)` adds up every student's marks in one line, so I don't need to go through each student with a loop. This is faster, especially for big data, and there is less chance of making index mistakes. I also avoided loops when printing the results:

- `np.where(passed, "PASS", "FAIL")` gives the result for every student at once.
- `np.column_stack` puts the names, totals, averages and results side by side, so the whole table prints with one `print`.

**axis=0 and axis=1.** The mark sheet has students as rows and subjects as columns, so its shape is (5, 3).

- `axis=1` goes across each row. It gives one value per student, with shape (5,).
- `axis=0` goes down each column. It gives one value per subject, with shape (3,).

For pass/fail I used `np.all(marks >= 40, axis=1)`. It checks whether all subjects in a row are 40 or more.

**Slicing and masks.**

- **Flip:** `image[:, ::-1]`, which reverses the columns.
- **Crop:** `image[top:bottom, left:right]`.
- **Threshold:** the mask `image > 125` with `np.where`, so pixels where the mask is True become 255 and the rest become 0.
- **Brighten:** can also take a mask. In the program I used it to brighten only the dark pixels (`image < 128`).

**Checking the input first.** NumPy does not stop you from using wrong data. It will happily average a mark of -10, and if you crop outside the image it just gives a smaller array without any error. So I wrote `check_marks()` and `check_image()`, which run before any calculation and raise an error if the data is wrong.

**The uint8 problem.** Images are normally stored as uint8, which can only hold 0 to 255. When I added 50 to 250 directly, the answer came out as 44 instead of 255, because the number wraps around. To fix this, I convert the image to int16 first, then add, clip to 0–255 and convert back to uint8.

**Functions.** I put each operation in its own function, like `brighten()` and `crop()`. This way the tests can call the same functions the program uses.

## 2. Limitations

- The marks and the image are typed into the code. The program cannot read them from a file or from the user.
- The pass mark (40) and the threshold (125) are fixed. One threshold will not work well for every image.
- If two students have the same top total, only the first one is shown as the topper.
- All subjects are out of 100 and count equally.
- An absent student (a missing mark) gives an error instead of being skipped.
- It only works for grayscale images, not colour images, and it does not save the edited arrays.
- Printing the table with `np.column_stack` turns the numbers into text. This is fine for showing them, but they cannot be used for calculations after that.

## 3. Improvements for Real-World Use

- Read the marks from a CSV file using `np.loadtxt`, and load real images using `plt.imread`.
- Use `np.nan` and `np.nanmean` for missing marks, so one absent student doesn't stop the whole program.
- Let the user choose the pass mark, the brightness amount and the threshold.
- Choose the threshold automatically based on the image, for example with Otsu's method.
- Add grades, ranks (`np.argsort`) and a bar chart of the subject averages.
- Support colour images, which have the shape (height, width, 3).
- Save the edited images and the results to files.