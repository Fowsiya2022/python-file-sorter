# Automatic File Sorter (Python)

## Overview
This project is a Python-based automation script that organises files within a directory into structured folders based on file type. It is designed to reduce manual effort and improve file management efficiency.

## Features
- Automatically sorts files into categories (HTML, images, text)
- Creates folders dynamically if they do not exist
- Handles multiple file types using file extensions
- Skips directories to prevent errors
- Provides feedback for unsupported file types

## Technologies Used
- Python
- os module (file and directory operations)
- shutil module (file movement and organisation)

## How It Works
1. Reads all files in a specified directory  
2. Checks each file’s extension  
3. Matches it to a predefined category  
4. Moves the file into the appropriate folder  
