# Simple Text-to-Audio Converter

A command-line tool to convert text from a `.txt` file into an `.mp3` audio file using Google's Text-to-Speech (gTTS) library.

### The Problem It Solves

This script allows you to turn articles, notes, or any text document into an audio file that you can listen to on the go, making it easier to consume content while commuting, exercising, or multitasking.

### Features
- Reads any `.txt` file.
- Supports multiple languages (e.g., English, Russian, Ukrainian).
- Creates a high-quality `.mp3` audio file.

### Installation & Usage

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/Yp-pro/Text-to-Audio-Converter.git
    cd Text-to-Audio-Converter
    ```

2.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

3.  **Run the script:**
    - Create a text file, for example `my_text.txt`.
    - Run the command:
        ```bash
        # For English text
        python converter.py my_text.txt
        
        # For Ukrainian text, specifying language and output file
        python converter.py my_text.txt --lang uk --output audio_output.mp3
        ```