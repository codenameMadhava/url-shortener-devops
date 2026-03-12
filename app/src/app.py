from flask import Flask, request, redirect, send_file
import string
import random
import redis

app = Flask(__name__)

# Connect to Redis
r = redis.Redis(host='redis', port=6379, decode_responses=True)

def generate_short_code():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=6))


@app.route('/')
def home():
    return send_file("index.html")


@app.route('/shorten', methods=['POST'])
def shorten():
    original_url = request.form['url']
    short_code = generate_short_code()

    r.set(short_code, original_url)

    return {"short_url": f"http://localhost:5000/{short_code}"}


@app.route('/<short_code>')
def redirect_url(short_code):

    url = r.get(short_code)

    if url:
        return redirect(url)

    return "URL not found", 404


if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5000)
