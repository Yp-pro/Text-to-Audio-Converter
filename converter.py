# converter.py
import os
import argparse
from gtts import gTTS

def convert_text_to_audio(input_file: str, output_file: str, lang: str):
    """Reads text from a file and converts it to an MP3 audio file."""
    try:
        with open(input_file, "r", encoding="utf-8") as f:
            text = f.read()
        
        if not text.strip():
            print("Error: The input file is empty.")
            return

        tts = gTTS(text=text, lang=lang)
        tts.save(output_file)
        print(f"Successfully converted '{input_file}' to '{output_file}'")

    except FileNotFoundError:
        print(f"Error: The file '{input_file}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

def main():
    parser = argparse.ArgumentParser(description="Converts a text file to an MP3 audio file using Google Text-to-Speech.")
    parser.add_argument("input", help="Path to the input .txt file.")
    parser.add_argument("-o", "--output", help="Path for the output .mp3 file (default: same name as input).")
    parser.add_argument("-l", "--lang", default="en", help="Language for the speech (e.g., 'en', 'ru', 'uk'). Default is 'en'.")
    args = parser.parse_args()

    output_filename = args.output
    if not output_filename:
        base_name = os.path.splitext(os.path.basename(args.input))[0]
        output_filename = f"{base_name}.mp3"

    convert_text_to_audio(args.input, output_filename, args.lang)

if __name__ == "__main__":
    main()