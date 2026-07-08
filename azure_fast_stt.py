import os
import json
import requests
from dotenv import load_dotenv
# Load environment variables from the .env file
load_dotenv()

SPEECH_REGION = os.environ.get('SPEECH_REGION')
SPEECH_KEY = os.environ.get('SPEECH_KEY')

# audio_file = "sample_audio/katiesteve.wav"

url = f"https://{SPEECH_REGION}.api.cognitive.microsoft.com/speechtotext/transcriptions:transcribe?api-version=2024-11-15"

def get_transcription(audio_buffer, audio_file:str = None) -> None:
    """
    Transcribe an audio file using the Microsoft Speech-to-Text API.

    Args:
        audio_file (str): The path to the audio file to transcribe.

    Returns:
        None
    """
    payload = {
        'definition': json.dumps({
            "locales": ["en-US"], 
            "diarization": {"maxSpeakers": 10, "enabled": True}
        })
    }
    if audio_file is not None:
        if not os.path.exists(audio_file):
            raise FileNotFoundError(f"Audio file '{audio_file}' not found.")
        audio_data = open(audio_file,'rb')
    else:
        audio_data = audio_buffer

    files=[('audio', ('file', audio_data, 'application/octet-stream'))]

    headers = {'Ocp-Apim-Subscription-Key': SPEECH_KEY}

    response = requests.request("POST", url, headers=headers, data=payload, files=files)

    if response.status_code == 200:
        return response.json()
    else:
        print("Error:", response.status_code, response.text)
        return {"error": response.text}

if __name__ == "__main__":
    get_transcription(audio_file)