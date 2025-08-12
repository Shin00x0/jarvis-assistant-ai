import requests
import config

def text_to_speech_request(content):
    CHUNK_SIZE = 1024
    voice_id = 'EXAVITQu4vr4xnSDxMaL'
    url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"

    headers = {
        "Accept": "audio/mpeg",
        "Content-Type": "application/json",
        "xi-api-key": config.API_KEY_ELEVENLABS
    }
    
    data = {
        "text": content,
        "model_id": "eleven_multilingual_v1",
        "voice_settings": {
            "stability": 0.55,
            "similarity_boost": 0.55
        }
    }

    response = requests.post(url, json=data, headers=headers)
    with open('out/output.mp3', 'wb') as f:
        for chunk in response.iter_content(chunk_size=CHUNK_SIZE):
            if chunk:
                f.write(chunk)
                

    
                
                

    
