import streamlit as st
import random
import speech_recognition as sr
import os


def load_chatbot_data(file_path):
    if not os.path.exists(file_path):
        st.error(f"File not found: {file_path}")
        return []
    
    with open(file_path, 'r', encoding='utf-8') as file:
        text = file.read().lower()

    sentences = [s.strip() for s in text.replace('!', '.').replace('?', '.').split('.') if s.strip()]
    return sentences

chatbot_sentences = load_chatbot_data("chatbot.txt")


def chatbot_response(user_input):
    user_input = user_input.lower()
    for sentence in chatbot_sentences:
        if user_input in sentence:
            return random.choice(chatbot_sentences)
    return "Sorry, I didn't understand that."


def transcribe_speech():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        st.info("🎙️ Listening... Speak now")
        audio = recognizer.listen(source)
    try:
        text = recognizer.recognize_google(audio)
        return text
    except sr.UnknownValueError:
        return "Sorry, I couldn't understand your speech."
    except sr.RequestError:
        return "Speech recognition service is unavailable."


st.title("🧠🎤 Speech-Enabled Chatbot")

input_mode = st.radio("Choose input method:", ("Text", "Speech"))

user_input = ""

if input_mode == "Text":
    user_input = st.text_input("Type your message:")

if input_mode == "Speech":
    if st.button("🎙️ Speak"):
        user_input = transcribe_speech()
        st.write("**You said:**", user_input)

if user_input:
    response = chatbot_response(user_input)
    st.success(f"🤖 Chatbot: {response}")

import difflib

def chatbot_response(user_input):
    user_input = user_input.lower()
    if not chatbot_sentences:
        return "No chatbot data loaded."
    
    # Find closest match
    closest_matches = difflib.get_close_matches(user_input, chatbot_sentences, n=1, cutoff=0.5)
    if closest_matches:
        return random.choice(chatbot_sentences)  # or return closest_matches[0] for exact match
    return "Sorry, I didn't understand that."