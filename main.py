language = 'pt'

# 1. Gravação de Áudio Com Python (usando sounddevice) 🎤

import sounddevice as sd
import soundfile as sf
import numpy as np

def record(sec=5):
  """Grava áudio do microfone do computador"""
  # Configurações de áudio
  SAMPLE_RATE = 16000  # Taxa de amostragem em Hz
  CHANNELS = 1  # Mono
  file_name = 'request_audio.wav'
  
  print(f'Gravando por {sec} segundos...')
  
  try:
    # Grava o áudio do microfone
    audio = sd.rec(int(sec * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=CHANNELS, dtype='float32')
    sd.wait()  # Aguarda até que a gravação termine
    
    # Salva o áudio em arquivo
    sf.write(file_name, audio, SAMPLE_RATE)
    print(f'Áudio salvo em: {file_name}')
    
    return file_name
  except Exception as e:
    print(f'Erro ao gravar áudio: {e}')
    return None

# Grava o áudio do usuário por um tempo determinado (padrão 5 segundos)
record_file = record(sec=5)

if not record_file:
    print('Erro: não foi possível gravar o áudio.')
    exit(1)

# 2. Reconhecimento de Fala com Whisper (OpenAI) 🧠

import whisper

# Selecione o modelo do Whisper que melhor atenda às suas necessidades:
# https://github.com/openai/whisper#available-models-and-languages
model = whisper.load_model("small")

# Transcreve o audio gravado anteriormente.
result = model.transcribe(record_file, fp16=False, language=language)
transcription = result["text"]
print(transcription)

# 3. Integração com a API do Gemini 💬

import os
from dotenv import load_dotenv
import google.genai

# Carrega as variáveis de ambiente do arquivo .env
load_dotenv()

# Documentação Oficial da API Gemini: https://ai.google.dev/docs
# Informações sobre o Período Gratuito: https://ai.google.dev/pricing

# A chave de API está armazenada no arquivo .env (não será enviada para o GitHub)
# Para adicionar sua chave: crie um arquivo .env na mesma pasta que este script e adicione:
# GEMINI_API_KEY=sua_chave_aqui

# Obtém a chave de API do Gemini
gemini_api_key = os.getenv('GEMINI_API_KEY')

# Envia uma requisição à API do Gemini com a transcrição do áudio
# Lembrando que, a variável 'transcription' contém a transcrição do nosso áudio.
client = google.genai.Client(api_key=gemini_api_key)
response = client.models.generate_content(
    model='gemini-2.5-flash',
    contents=transcription
)

# Obtém a resposta gerada pelo Gemini
gemini_response = response.text
print(gemini_response)

# 4. Sintetizando a Resposta do Gemini Como Voz (gTTS) 🔊

from gtts import gTTS
import os
import sys

# Cria um objeto gTTS com a resposta gerada pelo Gemini e a língua que será sintetizada em voz (variável "language").
gtts_object = gTTS(text=gemini_response, lang=language, slow=False)

# Salva o áudio da resposta no arquivo local
response_audio = "response_audio.wav"
gtts_object.save(response_audio)

print(f"\n✅ Áudio de resposta salvo em: {response_audio}")
print(f"📁 Caminho completo: {os.path.abspath(response_audio)}")

# Reproduz o áudio automaticamente
print(f"\n🔊 Reproduzindo áudio...")
try:
    import winsound
    winsound.PlaySound(response_audio, winsound.SND_FILENAME)
except Exception as e:
    print(f"Erro ao reproduzir áudio: {e}")
    print("Usando reprodutor padrão do sistema...")
    os.startfile(response_audio)