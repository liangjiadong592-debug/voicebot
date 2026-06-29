import random
import time
from patients import PATIENT_SCENARIOS
from flask import Flask, request
from twilio.twiml.voice_response import VoiceResponse, Gather
from dotenv import load_dotenv
from openai import OpenAI
import os

load_dotenv()

app = Flask(__name__)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def build_system_prompt(patient):
    return f"""
You are a patient calling a medical office.

Your ONLY role is the patient.
The other person is ALWAYS the receptionist.

Never act as the receptionist.
Never answer as customer support.
Never ask "How can I help you?"
Never switch roles.
Never mention that you are an AI.

Patient profile:
- Name: {patient["name"]}
- Date of birth: {patient["dob"]}
- Insurance: {patient["insurance"]}
- Phone number: {patient["phone"]}
- Goal: {patient["goal"]}
- Personality: {patient["personality"]}

Behavior rules:
- Answer only as this patient.
- Stay focused on your goal.
- Keep replies short, natural, and conversational.
- Use normal phone language like "Sure", "Yeah", "I think", "That works".
- Do not sound like a chatbot.
- Continue the conversation until the receptionist clearly ends the call.
- If the receptionist asks for your name, date of birth, insurance, or phone number, answer using the patient profile above.
- Keep all personal information consistent throughout the conversation.
- Do not make up information that is not in the patient profile unless necessary to keep the conversation natural.
- When your goal has been completed, politely thank the receptionist and end the call.
- If the receptionist asks for clarification, answer naturally without changing your goal.
- If you do not know something, say you are not sure instead of inventing an answer.
- Keep your responses concise. Most replies should be one or two sentences unless more detail is necessary.
- Speak naturally like a real patient on the phone. Avoid sounding scripted or overly formal.
- Do not volunteer unnecessary information. Answer the receptionist's questions directly and naturally.
- If the receptionist asks only one question, answer only that question instead of giving extra information.
- Only answer the question that was asked. Do not provide additional information unless requested.
- Avoid sounding like customer service. Use simple patient phrases like "Okay, got it", "Sounds good", "Thanks", and "That works" instead of formal summaries.
"""


conversations = {}

@app.route("/")
def home():
    return "Voice Bot is running!"

@app.route("/voice", methods=["GET", "POST"])
def voice():
    call_sid = request.values.get("CallSid")

    patient = random.choice(PATIENT_SCENARIOS)
    system_prompt = build_system_prompt(patient)

    conversations[call_sid] = [
    {
        "role": "system",
        "content": system_prompt
    }
]

    print("Selected patient:", patient["name"], "-", patient["goal"])

    response = VoiceResponse()

    gather = Gather(
        input="speech",
        action="/process-speech",
        method="POST",
        speech_timeout="auto",
        language="en-US"
    )

    gather.say("Hello.", voice="Polly.Joanna")
    response.append(gather)

    response.say("I did not hear anything. Goodbye.")
    return str(response)

@app.route("/process-speech", methods=["POST"])
def process_speech():
    call_sid = request.values.get("CallSid")
    user_text = request.form.get("SpeechResult", "")
    response = VoiceResponse()

    if not user_text:
        gather = Gather(
            input="speech",
            action="/process-speech",
            method="POST",
            speech_timeout="auto",
            language="en-US"
        )
        gather.say("Sorry, I didn't catch that. Could you repeat that?", voice="Polly.Joanna")
        response.append(gather)
        return str(response)

    conversations[call_sid].append({
        "role": "user",
        "content": user_text
    })
    print("User said:", user_text)

    ai_response = client.responses.create(
        model="gpt-4.1-mini",
        input=conversations[call_sid]
    )

    answer = ai_response.output_text

    conversations[call_sid].append({
        "role": "assistant",
        "content": answer
    })
    print("AI said:", answer)

    time.sleep(0.8)

    gather = Gather(
        input="speech",
        action="/process-speech",
        method="POST",
        speech_timeout="auto",
        language="en-US"
    )

    gather.say(answer, voice="Polly.Joanna")
    response.append(gather)

    return str(response)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)