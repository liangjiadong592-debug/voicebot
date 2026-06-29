# System Architecture

## Overview

This project is built around a simple Flask web server that handles Twilio voice requests. When a new phone call begins, the server randomly selects a patient scenario from `patients.py` and generates a system prompt describing the patient's identity, personality, and objective.

The AI receptionist's speech is transcribed by Twilio and sent to the Flask server. Each user message is stored in the conversation history, which is then passed to the OpenAI Responses API. The generated response is converted into speech using Twilio Text-to-Speech and played back to the receptionist. This process repeats until the conversation naturally ends.

---

## Design Decisions

The project uses Flask because it is lightweight and easy to integrate with Twilio webhooks. Conversation history is stored separately for each call using the Twilio Call SID, allowing the AI to maintain context throughout a conversation while keeping different phone calls isolated from each other.

Patient scenarios are separated into a dedicated file (`patients.py`) so that new test cases can be added without changing the application logic. Prompt engineering is used to encourage natural, concise responses and realistic patient behavior instead of scripted interactions.