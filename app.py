from flask import Flask, request

app = Flask(__name__)

# Example route
@app.route("/")
def home():
    return {"message": "Hello from Lab 9 CI Pipeline!"}

# Insecure example for SAST tools to detect
@app.route("/debug")
def debug():
    # Bad practice: using eval on user input (SAST will catch this)
    user_input = request.args.get("q", "")
    try:
        result = eval(user_input)  # <-- intentionally insecure
    except Exception as e:
        result = str(e)
    return {"result": result}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
