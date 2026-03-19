from flask import Flask, render_template, request, jsonify
import whisper
from google import genai
from gtts import gTTS
import os
import base64
import subprocess
import time

app = Flask(__name__)

# --- CONFIGURAÇÃO ---
MINHA_CHAVE_GEMINI = "aqui a sua chave de API do Gemini"
client = genai.Client(api_key=MINHA_CHAVE_GEMINI)

print("⌛ Carregando modelo Whisper (Small)...")
model_whisper = whisper.load_model("small")

LANG_MAP = {"Espanhol": "es", "Inglês": "en", "Francês": "fr", "Alemão": "de"}

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/traduzir', methods=['POST'])
def traduzir():
    try:
        data = request.json
        audio_b64 = data['audio'].split(',')[1]
        idioma_destino = data['idioma']
        
        if not os.path.exists('static'): os.makedirs('static')

        # 1. Salva o WebM original do navegador
        temp_input = "static/temp_audio.webm"
        input_wav = "static/input_audio.wav"
        
        with open(temp_input, "wb") as f:
            f.write(base64.b64decode(audio_b64))

        # --- CONVERSÃO DE PRECISÃO (O segredo está aqui) ---
        print("🔄 Convertendo e normalizando áudio...")
        if os.path.exists(input_wav): os.remove(input_wav)
        
        # Forçamos: 16kHz (padrão Whisper), 1 Canal (Mono), Codec PCM 16-bit
        subprocess.run([
            'ffmpeg', '-i', temp_input, 
            '-ar', '16000', 
            '-ac', '1', 
            '-c:a', 'pcm_s16le',
            input_wav, '-y'
        ], stdout=subprocess.DEVNULL, stderr=subprocess.STDOUT)
        
        # Verificação de diagnóstico no terminal
        if os.path.exists(input_wav):
            size = os.path.getsize(input_wav)
            print(f"📦 WAV gerado: {size} bytes")
        # --------------------------------------------------

        # 2. Transcrição
        print(f"🎤 Transcrevendo...")
        # Forçamos a linguagem PT para o Whisper não tentar adivinhar silêncio
        result = model_whisper.transcribe(input_wav, fp16=False, language='pt')
        texto_original = result["text"].strip()
        print(f"👉 Texto Detectado: '{texto_original}'")

        if not texto_original or len(texto_original) < 2:
            return jsonify({
                "original": "(Silêncio ou áudio baixo)", 
                "traduzido": "Não consegui te ouvir claramente. Fale mais perto do microfone.", 
                "audio_url": None
            })

        # 3. Tradução Gemini (Espanhol de Espanha)
        print(f"🤖 Traduzindo para {idioma_destino}...")
        prompt = (
            f"Traduza o texto para o espanhol da Espanha ou para {idioma_destino}: '{texto_original}'. "
            "Retorne APENAS a tradução direta, sem comentários."
        )
        response = client.models.generate_content(model="gemini-flash-latest", contents=prompt)
        texto_traduzido = response.text.strip()

        # 4. Voz gTTS
        sigla = LANG_MAP.get(idioma_destino, "es")
        # Nome com timestamp para o navegador não tocar áudio antigo do cache
        filename = f"resposta_{int(time.time())}.mp3"
        output_path = os.path.join("static", filename)
        
        # Limpa arquivos mp3 antigos
        for f in os.listdir("static"):
            if f.endswith(".mp3"): os.remove(os.path.join("static", f))
        
        tts = gTTS(text=texto_traduzido, lang=sigla)
        tts.save(output_path)

        return jsonify({
            "original": texto_original,
            "traduzido": texto_traduzido,
            "audio_url": f"/static/{filename}"
        })

    except Exception as e:
        print(f"❌ Erro: {e}")
        return jsonify({"erro": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)