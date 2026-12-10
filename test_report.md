# ArrayLab – Test Report

The tests are in the `run_tests()` function in `main.py`. They run every time you run `python main.py`. Each feature is tested with three kinds of input:

- **Typical:** normal values.
- **Boundary:** values at the edge, like 0, 100, 40 or 255.
- **Invalid:** wrong values. The program should give an error for these.

## Mark Sheet Tests

| No. | Feature | Type | Input | Expected | Output | Result |
|---|---|---|---|---|---|---|
| 1 | Total/Average | Typical | [85, 90, 78], [72, 65, 88] | Totals 253, 225; Averages 84.33, 75.0 | 253, 225; 84.33, 75.0 | PASS |
| 2 | Total/Average | Boundary | [0, 100, 40] | Total 140, Average 46.67 | 140, 46.67 | PASS |
| 3 | Total/Average | Invalid | [-10, 110, 50] and ["A", "B", "C"] | Error | ValueError, TypeError | PASS |
| 4 | Subject Average | Typical | [80, 60], [60, 40] | 70, 50 | 70, 50 | PASS |
| 5 | Subject Average | Boundary | Only one student [90, 45, 70] | 90, 45, 70 | 90, 45, 70 | PASS |
| 6 | Subject Average | Invalid | 1D list [85, 90, 78] | Error | ValueError | PASS |
| 7 | Pass/Fail | Typical | [85, 90, 78], [35, 55, 42] | PASS, FAIL | True, False | PASS |
| 8 | Pass/Fail | Boundary | [40, 40, 40], [39, 100, 100] | PASS, FAIL | True, False | PASS |
| 9 | Pass/Fail | Invalid | [50, missing, 60] | Error | ValueError | PASS |

## Image Tests

| No. | Feature | Type | Input | Expected | Output | Result |
|---|---|---|---|---|---|---|
| 10 | Brighten | Typical | [50, 100], [150, 200] | [100, 150], [200, 250] | [100, 150], [200, 250] | PASS |
| 11 | Brighten | Boundary | [0, 250, 255] | [50, 255, 255] | [50, 255, 255] | PASS |
| 12 | Brighten | Invalid | [-10, 300] | Error | ValueError | PASS |
| 13 | Flip | Typical | [10, 20], [30, 40] | [20, 10], [40, 30] | [20, 10], [40, 30] | PASS |
| 14 | Flip | Boundary | 1x1 image [7] | [7] | [7] | PASS |
| 15 | Flip | Invalid | 1D array [1, 2, 3] | Error | ValueError | PASS |
| 16 | Crop | Typical | 3x3 image, rows 0-1, cols 0-1 | [10, 20], [40, 50] | [10, 20], [40, 50] | PASS |
| 17 | Crop | Boundary | Crop the whole 3x3 image | Same image | Same image | PASS |
| 18 | Crop | Invalid | Rows 0 to 5 in a 3x3 image | Error | ValueError | PASS |
| 19 | Threshold | Typical | [50, 150], [100, 200] | [0, 255], [0, 255] | [0, 255], [0, 255] | PASS |
| 20 | Threshold | Boundary | [125, 126] | [0, 255] | [0, 255] | PASS |
| 21 | Threshold | Invalid | [-10, 300] | Error | ValueError | PASS |

**Total: 21 tests, 21 passed, 0 failed.**

## How the results were verified

1. **By hand.** I worked out the expected answers on paper first. For example, Student 1's total is 85 + 90 + 78 = 253 and the average is 253 / 3 = 84.33. The Maths average is (85 + 72 + 95 + 60 + 35) / 5 = 69.4. The program gave the same answers.
2. **Using assert.** Each test compares the program's output with the expected answer using `np.array_equal`, or `np.allclose` for decimals. If they did not match, the program would stop with an AssertionError.
3. **Invalid inputs.** The `gives_error()` function checks that the program raises an error instead of giving a wrong answer.
4. **Checking the tests work.** I removed the int16 change from `brighten()` on purpose. Test 11 then failed, because 250 + 50 became 44 instead of 255. When I put it back, it passed again. This shows the tests really check the code.
5. **Shapes.** All the shapes printed with `.shape` matched what I expected (see `shape_log.txt`).
6. **By looking.** In `output.png`:
   - the flipped image is a mirror of the original
   - the crop is the top-left corner
   - the threshold image is only black and white