# ColorDrop

## Demo
Demo Video: <URL>

## GitHub Repository
GitHub Repo: <URL>

## Description
This project is called ColorDrop, and it’s a small desktop application made with Python. The main idea is to let users pick colors easily, either from a color wheel or directly from anywhere on their screen using an eyedropper tool. Once a color is picked, it shows a preview, the RGB and HEX values, and saves it in a palette so users can click it again later. 

I had to do some research to figure out how to convert HSV colors to RGB, because Python’s standard libraries don’t provide a simple function for it. I looked at formulas online and experimented with different ways to calculate the RGB values based on the hue angle, saturation, and value. After testing a few versions, I ended up with this function, which correctly generates the RGB colors for the color wheel.

I also had to learn more about Tkinter, which is the library I used to create the graphical interface. I researched how to display images on a canvas, handle button clicks, and manage windows for things like the color wheel and the eyedropper tool.
I used pyautogui as well because the colordropper function wasn't working well and would sometimes display wrong colors. 
  
The project includes a few Python files. The main file, project.py, has all the logic for displaying the color wheel, running the eyedropper, updating the color preview, and managing the saved palette. There’s also an image generating function that creates the color wheel dynamically, so no extra image files are needed.

I designed this project to practice GUI programming, handling user input, and working with colors in Python. In the future, I’d like to improve it by adding drag and drop for saved colors, copy to clipboard functionality for HEX/RGB, and maybe even a larger palette with more customization options. The goal was to make a small but functional and visually clear tool that anyone could use to pick colors for design or coding purposes.