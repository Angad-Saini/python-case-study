# ArrayLab – Test Report

## 1. Mark-Sheet Analysis

| Test | Input | Expected Result | Actual Result |
|---|---|---|---|
| Typical | 85, 90, 78 | Average = 84.33 | PASS |
| Boundary | 0, 100, 40 | Average = 46.67 | PASS |
| Invalid | -10, 110, 50 | Invalid marks detected | PASS |

## 2. Image Processing

| Test | Input | Expected Result | Actual Result |
|---|---|---|---|
| Brightness (Typical) | 50, 100, 150, 200 | 100, 150, 200, 250 | PASS |
| Brightness (Boundary) | 0, 255 | 50, 255 | PASS |
| Horizontal Flip | 10, 20 / 30, 40 | 20, 10 / 40, 30 | PASS |
| Cropping | 3 × 3 image | Correct 2 × 2 section | PASS |
| Thresholding | 50, 150 / 100, 200 | 0, 255 / 0, 255 | PASS |
| Threshold Boundary | 125, 126 | 0, 255 | PASS |
| Invalid Image | -10, 300 | Invalid pixel values detected | PASS |

## 3. Verification

- Mark totals and averages were verified using NumPy assertions.
- Boundary marks were checked against expected averages.
- Invalid marks and pixel values were detected using boolean conditions.
- Brightness, flipping, cropping and thresholding were checked against expected arrays.
- Image transformations were visually inspected using Matplotlib.
- Array dimensions were verified using NumPy's `.shape` attribute.

## 4. Test Summary

A total of 10 automated tests were executed successfully.

- Mark-sheet tests: 3 passed.
- Image-processing tests: 7 passed.
- Failed tests: 0.

## Conclusion

The program successfully performs mark-sheet analysis and grayscale image editing. All 10 automated tests passed, confirming that the implemented NumPy operations produce the expected results.