from flask import Flask, render_template, request, jsonify

app = Flask(__name__, static_folder='asetberharga')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process():
    # Parsing parameter dari form POST
    data = request.form.get('inputData')
    
    if data:
        result = f"Data yang Anda kirim: {data}"
        return jsonify({'status': 'success', 'message': result})
    else:
        return jsonify({'status': 'error', 'message': 'Data tidak boleh kosong!'})

if __name__ == '__main__':
    app.run(debug=True)