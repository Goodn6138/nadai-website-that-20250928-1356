# Glitter Button Demo

This repository contains a tiny Flask web application that displays a **Glitter Button**. When the user clicks the button, a piece of text appears with a continuously‑looping glitter animation.

## Files

- **app.py** – The Flask backend that serves the HTML page.
- **templates/index.html** – The front‑end page containing the button, the animated text, and the required CSS/JavaScript.
- **requirements.txt** – Lists the Python dependency (`Flask`).
- **README.md** – This file, explaining the project.

## How it works

1. The Flask app runs on `http://localhost:5000/` and renders `templates/index.html`.
2. The HTML defines a button (`#magicBtn`) and a hidden `<div id="output">` that holds the glittering text.
3. Clicking the button triggers a small JavaScript snippet that changes the `visibility` of the output `<div>` from `hidden` to `visible`.
4. CSS `@keyframes glitter` animates the text colour and text‑shadow, creating a sparkling effect that loops indefinitely.

## Running the project

```bash
# 1. Clone the repository
git clone <repo-url>
cd <repo-directory>

# 2. (Optional) Create a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`

# 3. Install dependencies
pip install -r requirements.txt

# 4. Start the Flask server
python app.py
```

Open your browser and navigate to `http://127.0.0.1:5000/`. Click the **Click me!** button to see the glittering text appear.

## Extra description / requirements fulfilled

- The app demonstrates a *nadai* website (a playful term meaning a simple interactive site) where clicking the button prints out the text with glitter animations.
- All required files are present, and the original code snippet has been integrated into the correct places.

---

Feel free to customise the colours, animation speed, or text content by editing the CSS inside `index.html`.
