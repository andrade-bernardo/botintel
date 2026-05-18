import streamlit as str
from google import genai
from google.genai import types

# 1. Configuração da página da Web
str.set_page_config(page_title="Lumi AI", page_icon="🤖", layout="centered")
str.title("🤖 Lumi - Assistente Virtual")
str.caption("Seu assistente de inteligência artificial para qualquer assunto!")

# Configuração da personalidade do bot (Agora para uso geral!)
PERSONALIDADE = """
Você é o Lumi, um assistente virtual de inteligência artificial amigável, inteligente e prestativo.
Você não tem um foco específico: seu objetivo é ajudar o usuário com QUALQUER tipo de pergunta ou tarefa.
Seja capaz de falar sobre programação, redação, matemática, ciências, entretenimento, culinária e o que mais for solicitado.
Mantenha um tom acolhedor, use bom humor quando apropriado e formate suas respostas de forma clara e organizada usando markdown.
"""

# 2. Inicializa TUDO dentro do session_state para não perder as conexões com o recarregamento
if "client" not in str.session_state:
    # ALTERAÇÃO SEGURA: Agora ele busca a chave das configurações ocultas do servidor da nuvem
    GEMINI_KEY = str.secrets["GEMINI_API_KEY"]
    str.session_state.client = genai.Client(api_key=GEMINI_KEY)

if "chat" not in str.session_state:
    # Cria a sessão de chat usando o cliente salvo na memória
    str.session_state.chat = str.session_state.client.chats.create(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction=PERSONALIDADE,
            temperature=0.7
        )
    )
    # Lista visual para renderizar as bolhas de mensagens na tela
    str.session_state.mensagens = [
        {"role": "model", "content": "Olá! Eu sou o Lumi, seu assistente virtual. Sobre o que você quer conversar ou aprender hoje? 🚀"}
    ]

# 3. Desenha as mensagens antigas na tela toda vez que a página atualiza
for msg in str.session_state.mensagens:
    with str.chat_message(msg["role"]):
        str.markdown(msg["content"])

# 4. Caixa de entrada para o usuário digitar a nova mensagem
if pergunta := str.chat_input("Digite sua mensagem aqui..."):
    
    # Exibe a mensagem do usuário na tela instantaneamente
    with str.chat_message("user"):
        str.markdown(pergunta)
    str.session_state.mensagens.append({"role": "user", "content": pergunta})
    
    # Gera a resposta do bot com animação de carregamento
    with str.chat_message("model"):
        with str.spinner("Pensando..."):
            try:
                response = str.session_state.chat.send_message(pergunta)
                str.markdown(response.text)
                str.session_state.mensagens.append({"role": "model", "content": response.text})
            except Exception as e:
                str.error(f"Ops, ocorreu um erro: {e}")