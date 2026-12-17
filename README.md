# Report Reader

A Python prototype that sends a sample report image to Gemini for analysis. Use a synthetic example without personal data.

1. Install the client and image library with `python -m pip install google-genai pillow`.
2. Set `GEMINI_API_KEY` in your local environment. Keep the value outside the repository.
3. Set `REPORT_IMAGE` to a local file or place `sample.png` in the working directory.
4. Run `python index.python`. The script lists available models before processing the image.

This is an educational demo. Clinical interpretation requires a qualified professional.

## Local files

Keep synthetic inputs under `reports/` and point `REPORT_IMAGE` there. The script writes its response to `blood_report_analysis.txt`. Both paths and local environment files are ignored by Git. Review staged files before committing, especially if you use another image path.
