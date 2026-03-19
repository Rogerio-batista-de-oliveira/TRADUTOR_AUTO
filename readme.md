# 🤖 Android Voice Translator (AI-Powered)

Este é um tradutor de voz inteligente com interface inspirada no sistema Android. O aplicativo captura o áudio do usuário, identifica o idioma automaticamente, traduz para a língua selecionada (com foco em Castellano de España) e reproduz a tradução em áudio em tempo real.

---

## 🚀 Funcionalidades

* **Captura Automática:** Gravação de áudio via navegador com feedback visual (animação pulsar).
* **Identificação de Idioma (ASR):** Utiliza OpenAI Whisper para converter fala em texto com alta precisão.
* **Tradução Inteligente (LLM):** Processamento via Google Gemini Flash 2.0 para traduções contextuais e naturais.
* **Síntese de Voz (TTS):** Geração de áudio nativo para o idioma de destino.
* **Interface Responsiva:** Design Dark Mode moderno e intuitivo.

---

## 🛠️ Tecnologias e Frameworks

O projeto utiliza uma stack híbrida entre processamento local e APIs de nuvem:

### **Backend (Python)**
* **Flask:** Micro-framework para o servidor web e roteamento de APIs.
* **OpenAI Whisper (Modelo Small):** Reconhecimento de fala (Speech-to-Text) processado localmente.
* **Google GenAI SDK:** Integração com o modelo Gemini para tradução avançada.
* **gTTS (Google Text-to-Speech):** Biblioteca para conversão de texto em fala.
* **FFmpeg:** Motor de conversão e normalização de áudio (16kHz, Mono, PCM).

### **Frontend**
* **HTML5/CSS3:** Estrutura e estilização Dark Mode com animações em Keyframes.
* **JavaScript (Vanilla):** Manipulação de `MediaRecorder API` para captura de áudio e chamadas assíncronas (Fetch API).

---

## 📂 Estrutura do Projeto

```text
tradutor_auto/
├── static/              # Arquivos de áudio temporários (.wav, .mp3)
├── templates/           # Interface do usuário (HTML)
│   └── index.html       # Página principal com o robô Android
├── app.py               # Servidor Flask e lógica de IA
├── requirements.txt     # Dependências do projeto para instalação
├── .gitignore           # Filtro para arquivos não versionados
└── README.md            # Documentação do projeto