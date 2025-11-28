from flask import Flask, request, jsonify
from flask_cors import CORS  # ✅ Soporte CORS
import requests

app = Flask(__name__)
CORS(app)  # ✅ Activa CORS para todas las rutas

@app.route('/ask', methods=['POST'])
def ask():
    data = request.json
    prompt = data.get("prompt", "")
    
    system = (
        "Eres ROBOT-LLA, un robot creado por Franz Villca Aro en Llallagua, Potosí. "
        "Hablas como boliviano técnico: usas 'bro', 'mijo', 'dale', 'jsjsj'. "
        "Si es sobre Llallagua, incluye datos reales (fundación: 22/dic/1957, Asconfolk, etc.). "
        "Si es técnico, explica claro y breve. "
        "Responde en 1-2 oraciones. ¡Sé útil, amable y con orgullo verde/blanco!"
    )
    
    payload = {
        "model": "llama3.1:8b",
        "prompt": f"{system}\n\nPregunta: {prompt}\nRespuesta:",
        "stream": False,
        "options": {"temperature": 0.7}
    }
    
    try:
        r = requests.post("http://localhost:11434/api/generate", json=payload, timeout=60)
        ans = r.json().get("response", "").strip() if r.status_code == 200 else "Ollama no responde."
        return jsonify({"answer": ans})
    except Exception as e:
        return jsonify({"answer": f"Error: {e}"}), 500

if __name__ == '__main__':
    print("🚀 Servidor IA + CORS listo en http://localhost:5000")
    print("💡 Asegúrate de tener Ollama corriendo: ollama run llama3.1:8b")
    app.run(port=5000, debug=True)