# image-optimizer
Python based image optimizer that compresses images without compromising much image quality

This project is a simple image optimizer built using **Python** and the **Pillow** library.  
It helps reduce image file size while keeping good image quality.

---

## Features

- Resizes images while preserving aspect ratio
- Compresses images to reduce file size
- Converts images to compatible formats for compression
- Supports JPG, PNG, and WebP formats
- Automatically saves optimized images to an output folder

---

## Technologies Used

- Python 3
- Pillow (Python Imaging Library)

---

## How It Works

- The program loads an input image using the Pillow library
- If the image width exceeds a predefined limit, it is resized while maintaining the original aspect ratio
- Images are converted to RGB format when required to ensure compatibility with JPEG compression
- Compression is applied using a fixed quality level to reduce file size
- The optimized image is saved to the output directory

---

##  Motivation

Large image files can negatively impact website performance, loading speed, and storage usage.  
This project was created to explore practical image optimization techniques using Python and to build a simple and efficient tool that compresses images while preserving acceptable visual quality.

---

## Project Structure

image-optimizer/
├── optimizer.py
├── input.jpg
├── output_images/
└── README.md

---

## Installation

1. Install **Python 3** from:  
   https://www.python.org/

2. Install the **Pillow** library:
   ```bash
   pip install pillow

---

## Limitations

- Image compression is basic and may not always produce optimal results for all image types
- Compression quality is fixed and cannot be adjusted by the user
- Does not preserve advanced metadata (EXIF data)
- No graphical user interface (GUI); command-line use only
- Limited error handling for unsupported or corrupted image files
- Processing very large images may take more time and memory

---

## Future Improvements

- Allow users to choose compression quality levels
- Add a graphical user interface (GUI)
- Support more image formats
- Add batch processing for large image folders
- Add command-line arguments for better flexibility

