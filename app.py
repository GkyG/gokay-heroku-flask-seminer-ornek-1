from flask import Flask, render_template, request, jsonify
import numpy as np

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/generate', methods=['POST'])
def generate():
    data = request.get_json()

    amplitude = float(data.get('amplitude', 1.0))
    frequency = float(data.get('frequency', 1.0))
    phase = float(data.get('phase', 0.0))

    t = np.linspace(0, 2, 1000)
    y = amplitude * np.sin(2 * np.pi * frequency * t + np.radians(phase))

    return jsonify({'x': t.tolist(), 'y': y.tolist()})


if __name__ == '__main__':
    app.run(debug=True)