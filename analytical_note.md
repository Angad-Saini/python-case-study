# ArrayLab – Analytical Note

## 1. Design Choices

NumPy was used because it makes array calculations easier and faster. The axis parameter was used to calculate student-wise and subject-wise averages. Boolean masks were used for thresholding, while slicing was used for cropping images. Matplotlib was used to display the edited images.

## 2. Limitations

The program currently uses fixed student marks and a predefined grayscale image. It does not accept external files or user input. The image is also very small and is only suitable for demonstrating basic image-processing operations.

## 3. Future Improvements

The program could be improved by allowing users to enter student marks, load actual grayscale images, save edited images and generate detailed student performance reports. More image-editing operations could also be added.

## Conclusion

This project demonstrates how NumPy can be used for mathematical calculations and basic image processing without requiring explicit loops for array operations.