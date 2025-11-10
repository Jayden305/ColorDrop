# ColorDrop: A Simple Eyedropper Tool

## Repository
[https://github.com/JaydenMessiah/ColorDrop](https://github.com/JaydenMessiah/ColorDrop)

## Description
ColorDrop is a simple Python-based eyedropper tool that lets users select and identify colors from any image or area on their screen. It is relevant to digital arts and media because artists, designers, and animators frequently need to match and extract colors for consistent visual design.

## Features
- **Load Image**
  - Allows the user to load any image file into the program using a simple interface or file dialog.
- **Click to Pick Color**
  - When the user clicks anywhere on the image, the RGB and HEX color value of that pixel will be displayed.
- **Copy to Clipboard**
  - The selected color’s HEX code can be automatically copied to the clipboard for easy use in digital art or design software.
- **Display Color Preview**
  - A small color preview window shows the currently selected color.
- **Save Color Palette (Stretch Goal)**
  - Users can save a list of chosen colors as a palette file for later reference.

## Challenges
- Learning how to detect and extract pixel color data using libraries like Pillow or OpenCV.
- Implementing mouse event handling for clicking and selecting colors.
- Researching how to copy data to the clipboard in Python.
- Designing a simple but clear GUI using Tkinter or PyQt.

## Outcomes
**Ideal Outcome:**
- A fully functional GUI-based eyedropper tool that allows users to open an image, click to pick colors, copy their HEX values, and save a custom color palette.

**Minimal Viable Outcome:**
- A command-line or basic GUI program that loads an image and outputs the RGB/HEX color of a clicked pixel.

## Milestones

- **Week 1**
  1. Create and set up GitHub repository.
  2. Research libraries (Pillow, Tkinter, pyperclip).

- **Week 2**
  1. Implement basic image loading and display.
  2. Detect mouse clicks and extract pixel color data.

- **Week 3**
  1. Add color preview and HEX/RGB output.
  2. Add clipboard copy feature.

- **Week 4 (Final)**
  1. Polish interface and test program.
  2. Optional: Add save color palette feature.
  3. Record demonstration video and finalize README.
