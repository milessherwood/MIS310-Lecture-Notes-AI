# MIS 310 — AI Lecture-to-Notes Summarizer

This repository contains our Group 1 final project for MIS 310 at Central Connecticut State University. We developed a Python application that uses Google's Gemini AI to turn lecture documents into organized study notes.

## Project Features

- Upload PDF and TXT lecture documents.
- Extract readable text from uploaded files.
- Generate structured study notes using Google's Gemini API.
- Display generated notes in a Tkinter graphical interface.
- Export completed notes as a TXT file.
- Reset the application and handle common errors.

## Technologies Used

- **Python:** Main programming language.
- **Tkinter:** Creates the graphical user interface.
- **PyMuPDF:** Extracts text from PDF documents.
- **Google Gen AI SDK:** Connects the program to Google's Gemini API.
- **os:** Handles file paths and file operations.

## Installation

Install the required external packages:

```bash
python -m pip install pymupdf google-genai
```

## How to Run

1. Download `prototype.py`.
2. Obtain a Gemini API key through Google AI Studio.
3. Enter your API key locally in the program without publishing it.
4. Run the Python file.
5. Upload a PDF or TXT lecture document.
6. Select the summarization option to generate study notes.
7. Export your notes when finished.

**Note:** The public version does not include an API key. Users must supply their own to use the AI summarization feature.

## Group 1 Contributors

- **Kristaliz Aponte Otero:** Python prototype and GUI development.
- **Daynea McLean:** Executive summary, project description, and objectives.
- **Makaylee Coles:** Introduction.
- **Alla Jayash:** Conclusion.
- **Miles Sherwood:** APIs and tooling documentation, code explanations, and references.

## What I Learned

This project gave me experience working with AI APIs, explaining Python libraries, understanding GUI development, handling document data, and collaborating on a group programming assignment. It also helped me understand how applications communicate with external AI services and how different program functions work together.
