# ArrayLab - NumPy Marks and Image Lab
# Case Study No. 49
#
# Part 1: Mark sheet analysis
# Part 2: Simple grayscale image editing
# Part 3: Tests (typical, boundary and invalid inputs)
#
# All the calculations are done with NumPy, no for/while loops are used.

import numpy as np
import matplotlib.pyplot as plt

PASS_MARK = 40
THRESHOLD = 125


# ---------------- PART 1: MARK SHEET ----------------

def check_marks(marks):
    """Checks that the marks are valid. Raises an error if they are not."""
    marks = np.array(marks)

    if marks.ndim != 2:
        raise ValueError("Marks should be a 2D table (students x subjects)")
    if marks.size == 0:
        raise ValueError("Mark sheet is empty")
    if not np.issubdtype(marks.dtype, np.number) or marks.dtype == bool:
        raise TypeError("Marks should be numbers")
    if np.any(np.isnan(marks)):
        raise ValueError("Some marks are missing")
    if np.any((marks < 0) | (marks > 100)):
        raise ValueError("Marks should be between 0 and 100")

    return marks


def analyse_marks(marks):
    """Returns totals, averages, subject averages and pass/fail for a mark sheet."""
    # checking first so that wrong marks are not used in calculations
    marks = check_marks(marks)

    total = np.sum(marks, axis=1)              # axis=1 -> each student (row)
    average = np.mean(marks, axis=1)
    subject_average = np.mean(marks, axis=0)   # axis=0 -> each subject (column)

    # a student passes only if all subjects are >= 40
    passed = np.all(marks >= PASS_MARK, axis=1)

    return total, average, subject_average, passed


def marks_analysis():
    """Runs the mark sheet part of the project and prints the results."""
    marks = np.array([
        [85, 90, 78],
        [72, 65, 88],
        [95, 92, 91],
        [60, 75, 70],
        [35, 55, 42]
    ])

    students = np.array(["Student 1", "Student 2", "Student 3", "Student 4", "Student 5"])
    subjects = np.array(["Maths", "Science", "English"])

    print("\n========== MARK SHEET ==========")
    print("Subjects:", subjects)
    print(marks)

    total, average, subject_average, passed = analyse_marks(marks)

    # np.where gives PASS/FAIL for every student at once (no loop needed)
    result = np.where(passed, "PASS", "FAIL")

    # putting everything side by side in one table
    table = np.column_stack((students, total, np.round(average, 2), result))
    print("\nStudent, Total, Average, Result")
    print(table)

    print("\nSubject Averages:")
    print(np.column_stack((subjects, np.round(subject_average, 2))))

    print("\nHighest Mark:", np.max(marks))
    print("Lowest Mark:", np.min(marks))
    print("Topper:", students[np.argmax(total)])

    print("\n---- Shapes (Mark Sheet) ----")
    print("marks:", marks.shape)
    print("total:", total.shape)
    print("average:", average.shape)
    print("subject_average:", subject_average.shape)
    print("passed:", passed.shape)
    print("table:", table.shape)


# ---------------- PART 2: IMAGE LAB ----------------

def check_image(image):
    """Checks that the image is 2D with pixel values from 0 to 255."""
    image = np.array(image)

    if image.ndim != 2:
        raise ValueError("Image should be 2D (grayscale)")
    if image.size == 0:
        raise ValueError("Image is empty")
    if np.any((image < 0) | (image > 255)):
        raise ValueError("Pixel values should be between 0 and 255")

    return image.astype(np.uint8)


def brighten(image, amount=50, mask=None):
    """Adds 'amount' to the pixels. If a mask is given, only those pixels change."""
    image = check_image(image)

    # uint8 can only store 0-255, so 250 + 50 would wrap around to 44.
    # So I change it to int16 first, then clip, then change back to uint8.
    bright = np.clip(image.astype(np.int16) + amount, 0, 255).astype(np.uint8)

    if mask is None:
        return bright
    if np.array(mask).shape != image.shape:
        raise ValueError("Mask and image should be the same size")

    # where mask is True use the bright pixel, else keep the old one
    return np.where(mask, bright, image)


def flip(image):
    """Flips the image left to right."""
    image = check_image(image)
    return image[:, ::-1]


def crop(image, top, bottom, left, right):
    """Cuts out rows top to bottom and columns left to right."""
    image = check_image(image)
    rows, cols = image.shape

    # numpy does not give an error for a wrong crop, so I check it myself
    if top < 0 or left < 0 or bottom > rows or right > cols or top >= bottom or left >= right:
        raise ValueError("Crop is outside the image")

    return image[top:bottom, left:right]


def threshold(image, value=THRESHOLD):
    """Pixels brighter than 'value' become white (255), the rest become black (0)."""
    image = check_image(image)
    if value < 0 or value > 255:
        raise ValueError("Threshold should be between 0 and 255")

    mask = image > value              # boolean mask
    return np.where(mask, 255, 0).astype(np.uint8)


def image_lab():
    """Runs the image part of the project and shows the images."""
    image = np.array([
        [0, 50, 100, 150],
        [50, 100, 150, 200],
        [100, 150, 200, 255],
        [150, 200, 255, 255]
    ], dtype=np.uint8)

    bright_image = brighten(image)

    dark_mask = image < 128                          # only the dark pixels
    dark_bright_image = brighten(image, 50, dark_mask)

    flipped_image = flip(image)
    cropped_image = crop(image, 0, 2, 0, 2)
    threshold_image = threshold(image)

    print("\n========== IMAGE LAB ==========")
    print("Original:\n", image)
    print("Brightened:\n", bright_image)
    print("Only dark pixels brightened:\n", dark_bright_image)
    print("Flipped:\n", flipped_image)
    print("Cropped:\n", cropped_image)
    print("Threshold:\n", threshold_image)

    print("\n---- Shapes (Image) ----")
    print("image:", image.shape)
    print("bright_image:", bright_image.shape)
    print("dark_mask:", dark_mask.shape)
    print("dark_bright_image:", dark_bright_image.shape)
    print("flipped_image:", flipped_image.shape)
    print("cropped_image:", cropped_image.shape)
    print("threshold_image:", threshold_image.shape)

    # showing all images using subplots
    plt.figure(figsize=(10, 7))

    plt.subplot(2, 3, 1)
    plt.imshow(image, cmap="gray", vmin=0, vmax=255)
    plt.title("Original")
    plt.axis("off")

    plt.subplot(2, 3, 2)
    plt.imshow(bright_image, cmap="gray", vmin=0, vmax=255)
    plt.title("Brightened")
    plt.axis("off")

    plt.subplot(2, 3, 3)
    plt.imshow(dark_bright_image, cmap="gray", vmin=0, vmax=255)
    plt.title("Dark Pixels Brightened (Mask)")
    plt.axis("off")

    plt.subplot(2, 3, 4)
    plt.imshow(flipped_image, cmap="gray", vmin=0, vmax=255)
    plt.title("Flipped")
    plt.axis("off")

    plt.subplot(2, 3, 5)
    plt.imshow(cropped_image, cmap="gray", vmin=0, vmax=255)
    plt.title("Cropped")
    plt.axis("off")

    plt.subplot(2, 3, 6)
    plt.imshow(threshold_image, cmap="gray", vmin=0, vmax=255)
    plt.title("Threshold")
    plt.axis("off")

    plt.tight_layout()
    plt.savefig("output.png")


# ---------------- PART 3: TESTS ----------------

def gives_error(function, *inputs):
    """Returns True if the function raises an error for these inputs."""
    try:
        function(*inputs)
        return False
    except (ValueError, TypeError):
        return True


def run_tests():
    """Tests every feature with typical, boundary and invalid inputs."""
    print("\n========== TESTS ==========")

    # --- Totals and averages ---
    total, average, subject_average, passed = analyse_marks([[85, 90, 78], [72, 65, 88]])
    assert np.array_equal(total, [253, 225])
    assert np.allclose(average, [84.33, 75.0], atol=0.01)
    print("Test 1  - Totals/Averages (typical): PASS")

    total, average, subject_average, passed = analyse_marks([[0, 100, 40]])
    assert total[0] == 140
    assert np.isclose(average[0], 46.67, atol=0.01)
    print("Test 2  - Totals/Averages (boundary 0 and 100): PASS")

    assert gives_error(analyse_marks, [[-10, 110, 50]])
    assert gives_error(analyse_marks, [["A", "B", "C"]])
    print("Test 3  - Totals/Averages (invalid marks): PASS")

    # --- Subject averages ---
    total, average, subject_average, passed = analyse_marks([[80, 60], [60, 40]])
    assert np.array_equal(subject_average, [70, 50])
    print("Test 4  - Subject Averages (typical): PASS")

    total, average, subject_average, passed = analyse_marks([[90, 45, 70]])
    assert np.array_equal(subject_average, [90, 45, 70])
    print("Test 5  - Subject Averages (boundary, one student): PASS")

    assert gives_error(analyse_marks, [85, 90, 78])
    print("Test 6  - Subject Averages (invalid, 1D list): PASS")

    # --- Pass / Fail ---
    total, average, subject_average, passed = analyse_marks([[85, 90, 78], [35, 55, 42]])
    assert np.array_equal(passed, [True, False])
    print("Test 7  - Pass/Fail (typical): PASS")

    total, average, subject_average, passed = analyse_marks([[40, 40, 40], [39, 100, 100]])
    assert np.array_equal(passed, [True, False])
    print("Test 8  - Pass/Fail (boundary 40 and 39): PASS")

    assert gives_error(analyse_marks, [[50, np.nan, 60]])
    print("Test 9  - Pass/Fail (invalid, missing mark): PASS")

    # --- Brighten ---
    assert np.array_equal(brighten([[50, 100], [150, 200]]), [[100, 150], [200, 250]])
    print("Test 10 - Brighten (typical): PASS")

    assert np.array_equal(brighten([[0, 250, 255]]), [[50, 255, 255]])
    print("Test 11 - Brighten (boundary, 250 + 50 stays 255): PASS")

    assert gives_error(brighten, [[-10, 300]])
    print("Test 12 - Brighten (invalid pixels): PASS")

    # --- Flip ---
    assert np.array_equal(flip([[10, 20], [30, 40]]), [[20, 10], [40, 30]])
    print("Test 13 - Flip (typical): PASS")

    assert np.array_equal(flip([[7]]), [[7]])
    print("Test 14 - Flip (boundary, 1x1 image): PASS")

    assert gives_error(flip, [1, 2, 3])
    print("Test 15 - Flip (invalid, 1D array): PASS")

    # --- Crop ---
    test_image = [[10, 20, 30], [40, 50, 60], [70, 80, 90]]
    assert np.array_equal(crop(test_image, 0, 2, 0, 2), [[10, 20], [40, 50]])
    print("Test 16 - Crop (typical): PASS")

    assert np.array_equal(crop(test_image, 0, 3, 0, 3), test_image)
    print("Test 17 - Crop (boundary, whole image): PASS")

    assert gives_error(crop, test_image, 0, 5, 0, 2)
    print("Test 18 - Crop (invalid, outside image): PASS")

    # --- Threshold ---
    assert np.array_equal(threshold([[50, 150], [100, 200]]), [[0, 255], [0, 255]])
    print("Test 19 - Threshold (typical): PASS")

    assert np.array_equal(threshold([[125, 126]]), [[0, 255]])
    print("Test 20 - Threshold (boundary, 125 and 126): PASS")

    assert gives_error(threshold, [[-10, 300]])
    print("Test 21 - Threshold (invalid pixels): PASS")

    print("\nAll 21 tests passed!")


# ---------------- MAIN PROGRAM ----------------

if __name__ == "__main__":
    marks_analysis()
    image_lab()
    run_tests()
    plt.show()   # at the end so the window does not stop the program halfway