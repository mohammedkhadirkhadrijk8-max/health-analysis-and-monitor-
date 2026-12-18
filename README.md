# Report Reader

A Python prototype that sends a sample report image to Gemini for analysis. Use a synthetic example without personal data.

1. Use Python 3.11+ and run `python -m pip install -r requirements.txt`.
2. Set `GEMINI_API_KEY` in your local environment. Keep the value outside the repository.
3. Set `REPORT_IMAGE` to a local file or place `sample.png` in the working directory.
4. Run `python index.python`. Set `GEMINI_MODEL` to select a compatible model explicitly, or let the script check available models.

This is an educational demo. Clinical interpretation requires a qualified professional.

## Local files

Keep synthetic inputs under `reports/` and point `REPORT_IMAGE` there. The script writes its response to `blood_report_analysis.txt`. Both paths and local environment files are ignored by Git. Review staged files before committing, especially if you use another image path.

## Offline checks

Run `python -m unittest -v` from the project directory. The tests create temporary synthetic images and mock the Google client. They need no API key or network connection. A live run sends the selected image to Gemini and may consume quota. The script exits with an error if authentication fails or no text is returned.
