# Sustainable Crop Recommendation — Fullstack Demo

This project is a simple fullstack demo (Flask backend + static frontend) that recommends crops based on local conditions.

## Files
- `app.py` — Flask backend. Runs on port 5000 by default and serves the static frontend.
- `static/index.html` — Frontend UI
- `static/script.js` — Frontend logic calling the backend API
- `static/styles.css` — Styling
- `static/sample_data.csv` — Example crop dataset you can edit
- `requirements.txt` — Python dependencies

## How to run in VS Code
1. Unzip the project and open the folder in VS Code.
2. (Recommended) Create a virtual environment:
   - `python -m venv venv`
   - On Windows: `venv\\Scripts\\activate`
   - On macOS/Linux: `source venv/bin/activate`
3. Install dependencies:
   - `pip install -r requirements.txt`
4. Run the app:
   - `python app.py`
   - Or set FLASK_APP and use `flask run`.
5. Open `http://127.0.0.1:5000/` in your browser. The frontend will call the backend API automatically.

## Notes & Next steps
- The scoring algorithm is a simple demo. For production, integrate validated agronomy models, satellite/soil data, and environmental impact factors.
- You can modify `static/sample_data.csv` to add more crops or tune parameters. The backend reads the CSV on startup.
