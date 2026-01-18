# 🎤 Whisper e TTS - Speech to Text to Speech

Um projeto Python que combina **Reconhecimento de Fala (Whisper)**, **IA Conversacional (Gemini)** e **Síntese de Voz (gTTS)** para criar um assistente de voz completo.

## 🚀 Funcionalidades

- 🎤 **Gravação de Áudio**: Captura áudio do seu microfone
- 🧠 **Transcrição**: Converte áudio em texto usando OpenAI Whisper
- 💬 **Resposta IA**: Processa com o Google Gemini
- 🔊 **Síntese de Voz**: Converte resposta em áudio com gTTS
- ▶️ **Reprodução Automática**: Reproduz o áudio da resposta

## 📋 Pré-requisitos

- Python 3.8+
- Microfone conectado ao computador
- Chave de API do Google Gemini (gratuita)

## 🔑 Configuração da Chave API

1. Acesse [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Clique em "Get API Key"
3. Copie sua chave

## 📦 Instalação

1. Clone o repositório:
```bash
git clone https://github.com/seu-usuario/whisper-e-tts.git
cd whisper-e-tts
```

2. Crie um ambiente virtual (recomendado):
```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate
```

3. Instale as dependências:
```bash
pip install -r requirements.txt
```

4. Crie um arquivo `.env` na raiz do projeto e adicione sua chave:
```
GEMINI_API_KEY=sua_chave_aqui
```

> ⚠️ **Importante**: O arquivo `.env` **não será versionado** no Git (está no `.gitignore`). Sua chave estará segura!

## 🎯 Como Usar

Execute o script principal:

```bash
python main.py
```

O programa irá:
1. Começar a gravar seu áudio (5 segundos por padrão)
2. Transcrever o que você disse
3. Enviar para o Gemini
4. Receber uma resposta
5. Converter em áudio
6. Reproduzir automaticamente

## 📝 Exemplo de Uso

```
Gravando por 5 segundos...
Áudio salvo em: request_audio.wav

[Sua transcrição]
Quando foi criado o ChatGPT?

[Resposta do Gemini]
O ChatGPT foi lançado ao público em 30 de novembro de 2022...

✅ Áudio de resposta salvo em: response_audio.wav
🔊 Reproduzindo áudio...
```

## 🔧 Personalização

### Alterar duração da gravação
Abra `main.py` e na etapa 1, modifique:
```python
record_file = record(sec=10)  # Mude para 10 segundos
```

### Alterar idioma
Modifique a primeira linha de `main.py`:
```python
language = 'en'  # Para inglês
language = 'es'  # Para espanhol
```

### Alterar modelo Gemini
Na etapa 3, mude o modelo:
```python
model='gemini-2.5-flash'  # Modelo atual (recomendado)
model='gemini-2.5-pro'    # Modelo mais poderoso
```

## 📂 Estrutura do Projeto

```
whisper-e-tts/
├── main.py                  # Script principal
├── requirements.txt         # Dependências do projeto
├── .env.example             # Exemplo de variáveis de ambiente
├── .gitignore               # Arquivos ignorados pelo Git
└── README.md                # Este arquivo
```

## 🛠️ Arquitetura

```
┌─────────────┐
│  Microfone  │
└──────┬──────┘
       │ (áudio)
       ▼
┌──────────────────┐
│  Sounddevice    │ (grava)
└──────┬───────────┘
       │
       ▼
┌──────────────────┐
│  Whisper (OpenAI)│ (transcreve)
└──────┬───────────┘
       │ (texto)
       ▼
┌──────────────────┐
│  Gemini (Google) │ (processa)
└──────┬───────────┘
       │ (resposta)
       ▼
┌──────────────────┐
│  gTTS            │ (sintetiza)
└──────┬───────────┘
       │ (áudio)
       ▼
┌──────────────────┐
│  Winsound        │ (reproduz)
└──────────────────┘
```

## 📚 Dependências

| Pacote | Versão | Propósito |
|--------|--------|----------|
| `openai-whisper` | 20250625 | Transcrição de áudio |
| `google-genai` | 1.59.0 | API do Gemini |
| `gTTS` | 2.5.4 | Síntese de voz |
| `python-dotenv` | 1.2.1 | Gerenciamento de variáveis |
| `sounddevice` | 0.5.3 | Captura de áudio |
| `soundfile` | 0.13.1 | Manipulação de arquivos de áudio |

## 🐛 Solução de Problemas

### "ModuleNotFoundError: No module named..."
```bash
pip install -r requirements.txt
```

### "Error: GEMINI_API_KEY not found"
Certifique-se de que o arquivo `.env` existe e contém sua chave:
```
GEMINI_API_KEY=sua_chave_aqui
```

### "Nenhum microfone detectado"
- Verifique se seu microfone está conectado
- Teste em: Configurações > Som > Entrada

### "Erro de limite da API"
O Gemini tem limites de requisições gratuitas. Aguarde alguns minutos antes de tentar novamente.

## 📄 Licença

Este projeto está sob a licença MIT. Veja o arquivo LICENSE para mais detalhes.

## 🤝 Contribuições

Contribuições são bem-vindas! Sinta-se à vontade para:
- Abrir uma issue com sugestões
- Fazer um fork e enviar um pull request
- Reportar bugs

## 💡 Ideias Futuras

- [ ] Interface gráfica (Tkinter/PyQt)
- [ ] Suporte a múltiplos idiomas
- [ ] Histórico de conversas
- [ ] Exportação de áudio em diferentes formatos
- [ ] Integração com outras APIs de IA
- [ ] Docker image

## 📮 Contato

Se tiver dúvidas ou sugestões, entre em contato ou abra uma issue no repositório.

---

**Desenvolvido com ❤️ usando Python**
