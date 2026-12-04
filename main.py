import numpy as np
import matplotlib.pyplot as plt

def marks_analysis():
    """Analyse student marks using NumPy arrays."""

    # Creating a mark sheet using NumPy
    marks = np.array([
        [85, 90, 78],
        [72, 65, 88],
        [95, 92, 91],
        [60, 75, 70]
    ])

    students = ["Student 1", "Student 2", "Student 3", "Student 4"]
    subjects = ["Maths", "Science", "English"]

    print("\n========== MARK SHEET ==========")

    print("\nOriginal Marks:")
    print(marks)

    # Calculate total marks of each student
    total = np.sum(marks, axis=1)

    # Calculate average marks of each student
    average = np.mean(marks, axis=1)

    # Calculate average marks in each subject
    subject_average = np.mean(marks, axis=0)

    # Find highest and lowest marks
    highest = np.max(marks)
    lowest = np.min(marks)

    print("\nStudent Results:")

    for i in range(len(students)):
        print(students[i])
        print("Total:", total[i])
        print("Average:", round(average[i], 2))

    print("\nSubject Averages:")

    for i in range(len(subjects)):
        print(subjects[i], ":", round(subject_average[i], 2))

    print("\nHighest Marks:", highest)
    print("Lowest Marks:", lowest)

    # Checking whether students passed or failed
    passed = np.all(marks >= 40, axis=1)

    print("\nPass/Fail Results:")

    for i in range(len(students)):
        if passed[i]:
            print(students[i], ": PASS")
        else:
            print(students[i], ": FAIL")

    # Input validation
    if np.any((marks < 0) | (marks > 100)):
        print("\nInvalid marks detected!")
    else:
        print("\nAll marks are valid.")

    # Displaying array shapes
    print("\n========== MARK SHEET SHAPES ==========")
    print("Marks:", marks.shape)
    print("Student Totals:", total.shape)
    print("Student Averages:", average.shape)
    print("Subject Averages:", subject_average.shape)
    print("Pass/Fail Results:", passed.shape)


def image_lab():
    """Perform basic grayscale image editing using NumPy."""

    # Creating a small grayscale image
    image = np.array([
        [0, 50, 100, 150],
        [50, 100, 150, 200],
        [100, 150, 200, 255],
        [150, 200, 255, 255]
    ])

    # 1. Brightening the image
    bright_image = np.clip(image + 50, 0, 255)

    # 2. Flipping the image horizontally
    flipped_image = np.fliplr(image)

    # 3. Cropping the image
    cropped_image = image[0:2, 0:2]

    # 4. Applying threshold using a boolean mask
    mask = image > 125
    threshold_image = np.where(mask, 255, 0)

    # Displaying all images using Matplotlib
    plt.figure(figsize=(10, 7))

    plt.subplot(2, 3, 1)
    plt.imshow(image, cmap="gray", vmin=0, vmax=255)
    plt.title("Original Image")
    plt.axis("off")

    plt.subplot(2, 3, 2)
    plt.imshow(bright_image, cmap="gray", vmin=0, vmax=255)
    plt.title("Brightened Image")
    plt.axis("off")

    plt.subplot(2, 3, 3)
    plt.imshow(flipped_image, cmap="gray", vmin=0, vmax=255)
    plt.title("Flipped Image")
    plt.axis("off")

    plt.subplot(2, 3, 4)
    plt.imshow(cropped_image, cmap="gray", vmin=0, vmax=255)
    plt.title("Cropped Image")
    plt.axis("off")

    plt.subplot(2, 3, 5)
    plt.imshow(threshold_image, cmap="gray", vmin=0, vmax=255)
    plt.title("Threshold Image")
    plt.axis("off")

    plt.tight_layout()
    plt.show()

    # Displaying array shapes
    print("\n========== IMAGE SHAPES ==========")
    print("Original Image:", image.shape)
    print("Brightened Image:", bright_image.shape)
    print("Flipped Image:", flipped_image.shape)
    print("Cropped Image:", cropped_image.shape)
    print("Threshold Image:", threshold_image.shape)


def run_tests():
    """Test mark-sheet calculations and image editing operations."""

    print("\n========== AUTOMATED TEST REPORT ==========")

    # MARK-SHEET TESTS

    print("\n--- MARK-SHEET TESTS ---")

    # Test 1: Typical marks
    typical_marks = np.array([
        [85, 90, 78],
        [72, 65, 88]
    ])

    expected_total = np.array([253, 225])
    expected_average = np.array([84.333333, 75.0])

    assert np.array_equal(np.sum(typical_marks, axis=1), expected_total)
    assert np.allclose(np.mean(typical_marks, axis=1), expected_average)

    print("Test 1 - Typical Marks: PASS")

    # Test 2: Boundary marks
    boundary_marks = np.array([
        [0, 100, 40]
    ])

    assert np.all((boundary_marks >= 0) & (boundary_marks <= 100))
    assert np.isclose(np.mean(boundary_marks), 46.6666667)

    print("Test 2 - Boundary Marks: PASS")

    # Test 3: Invalid marks
    invalid_marks = np.array([
        [-10, 110, 50]
    ])

    invalid_detected = np.any(
        (invalid_marks < 0) | (invalid_marks > 100)
    )

    assert invalid_detected

    print("Test 3 - Invalid Marks: PASS")

    # IMAGE PROCESSING TESTS

    print("\n--- IMAGE PROCESSING TESTS ---")

    # Test 4: Brightness - Typical
    test_image = np.array([
        [50, 100],
        [150, 200]
    ])

    bright = np.clip(test_image + 50, 0, 255)

    expected_bright = np.array([
        [100, 150],
        [200, 250]
    ])

    assert np.array_equal(bright, expected_bright)

    print("Test 4 - Brightness (Typical): PASS")

    # Test 5: Brightness - Boundary
    boundary_image = np.array([
        [0, 255]
    ])

    bright = np.clip(boundary_image + 50, 0, 255)

    expected_bright = np.array([
        [50, 255]
    ])

    assert np.array_equal(bright, expected_bright)

    print("Test 5 - Brightness (Boundary): PASS")

    # Test 6: Horizontal Flip
    test_image = np.array([
        [10, 20],
        [30, 40]
    ])

    flipped = np.fliplr(test_image)

    expected_flip = np.array([
        [20, 10],
        [40, 30]
    ])

    assert np.array_equal(flipped, expected_flip)

    print("Test 6 - Horizontal Flip: PASS")

    # Test 7: Cropping
    test_image = np.array([
        [10, 20, 30],
        [40, 50, 60],
        [70, 80, 90]
    ])

    cropped = test_image[0:2, 0:2]

    expected_crop = np.array([
        [10, 20],
        [40, 50]
    ])

    assert np.array_equal(cropped, expected_crop)

    print("Test 7 - Cropping: PASS")

    # Test 8: Thresholding
    test_image = np.array([
        [50, 150],
        [100, 200]
    ])

    threshold = np.where(test_image > 125, 255, 0)

    expected_threshold = np.array([
        [0, 255],
        [0, 255]
    ])

    assert np.array_equal(threshold, expected_threshold)

    print("Test 8 - Thresholding: PASS")

    # Test 9: Threshold Boundary
    boundary_image = np.array([
        [125, 126]
    ])

    threshold = np.where(boundary_image > 125, 255, 0)

    expected_threshold = np.array([
        [0, 255]
    ])

    assert np.array_equal(threshold, expected_threshold)

    print("Test 9 - Threshold Boundary: PASS")

    # Test 10: Invalid Image
    invalid_image = np.array([
        [-10, 300]
    ])

    invalid_detected = np.any(
        (invalid_image < 0) | (invalid_image > 255)
    )

    assert invalid_detected

    print("Test 10 - Invalid Image: PASS")

    print("\nAll automated tests completed successfully!")

# MAIN PROGRAM

marks_analysis()
image_lab()
run_tests()