# Guess the Number Game for Kids

A simple **web‑based** version of the classic "Guess the Number" game, built with Python, Flask, and a tiny HTML front‑end. The game is designed for children:

- The computer picks a random number between **1 and 100**.
- Kids type their guess into a text box and click **Guess**.
- The page instantly tells them if the guess is **too low**, **too high**, or **correct**.
- When the correct number is found, a celebratory message appears and the input is disabled.

## Files in this repository

| File | Purpose |
|------|---------|
| `index.html` | Minimal front‑end UI with an input field, a button, and JavaScript that talks to the Flask backend via a `/guess` POST request. |
| `app.py` | Flask application that:
| | • Serves `index.html`.
| | • Holds the game logic (random secret number, attempt counter, win detection).
| | • Includes the original console‑based `guess_the_number` function from the prompt (kept for reference and can be run directly). |
| `requirements.txt` | Lists the Python dependency – **Flask**. |
| `README.md` | This documentation. |

## How it works

1. **Server start** – Run `python app.py`. Flask starts on `http://localhost:5000`.
2. **Browser** – Open the URL in a browser; `index.html` is served.
3. **Gameplay** – Each click on **Guess** sends the entered number to `/guess`.
   - The server compares the guess with the secret number, updates the attempt count, and returns a JSON response containing a message and a `finished` flag.
   - The front‑end displays the message and disables the button when the game is finished.

## Running the project locally

```bash
# 1. Clone the repository (or copy the files into a folder)
git clone <repo‑url>
cd <repo‑folder>

# 2. Create a virtual environment (optional but recommended)
python -m venv venv
source venv/bin/activate   # on Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Start the Flask app
python app.py
```

Open your browser and navigate to `http://localhost:5000`. Enjoy guessing!

## Extending the project

- **Persist state per user** – Use Flask sessions or a lightweight database so each child gets their own secret number.
- **Add graphics** – Replace the plain text messages with fun images or animations.
- **Mobile friendly** – Adjust the CSS to look good on tablets and phones.

Happy coding and happy guessing! 🎉