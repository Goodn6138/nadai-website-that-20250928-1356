import random
from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__)

# ---------------------------------------------------------------------------
# Original console‑based game (provided in the prompt).  It is kept here as a
# reference and can be run directly from the command line if desired.
# ---------------------------------------------------------------------------

def guess_the_number():
    print("Welcome to the Guess the Number Game!")
    print("I'm thinking of a number between 1 and 100.")
    secret = random.randint(1, 100)
    attempts = 0

    while True:
        try:
            guess = int(input("Enter your guess: "))
            attempts += 1
            if guess < secret:
                print("Too low! Try a bigger number.")
            elif guess > secret:
                print("Too high! Try a smaller number.")
            else:
                print(f"🎉 Great job! You guessed it in {attempts} tries!")
                break
        except ValueError:
            print("Please enter a valid number.")

# ---------------------------------------------------------------------------
# Web version – a very small stateful Flask app.
# ---------------------------------------------------------------------------

# Global game state (simple for a demo; not suitable for production).
secret_number = random.randint(1, 100)
attempts = 0
finished = False

@app.route('/')
def serve_index():
    return send_from_directory('.', 'index.html')

@app.route('/guess', methods=['POST'])
def handle_guess():
    global attempts, finished, secret_number
    if finished:
        return jsonify({"message": "Game over! Refresh the page to start a new game.", "finished": True})
    data = request.get_json()
    guess = data.get('guess')
    attempts += 1
    if guess < secret_number:
        message = "Too low! Try a bigger number."
    elif guess > secret_number:
        message = "Too high! Try a smaller number."
    else:
        message = f"🎉 Great job! You guessed it in {attempts} tries!"
        finished = True
    return jsonify({"message": message, "finished": finished})

if __name__ == '__main__':
    # Run the web server.  The console version can still be started by calling
    # guess_the_number() manually.
    app.run(host='0.0.0.0', port=5000, debug=True)
