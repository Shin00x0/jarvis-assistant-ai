import os
#import pyglet
import winsound

from audio import AudioRecorder,Transcriber,transcribe_text
from eleven_labs import text_to_speech_request
from chatgpt import chatgpt_request


import sounddevice as sd
import soundfile as sf

def play_audio(audio_file):
    data, fs = sf.read(audio_file)  # Leer archivo de audio
    sd.play(data, fs)  # Reproducir audio
    status = sd.wait()  # Esperar hasta que finalice la reproducción


# TODO: El codigo es muy lento necesito mejorar el codigo
def run():
    # iniciar la conexio con el microfono
    recorder = AudioRecorder("input/input.mp3")
    c = True
        
    # TODO: Implementar una forma de parar la grabacion
    while c:
        recorder.start() # disminuir la cantidad de segundos de termino del codigo
        text = Transcriber().transcribe("input/input.mp3")
        message = chatgpt_request(text) # mandar la solicitud del mensaje a chatgpt
        text_to_speech_request(message)
        play_audio('out/output.mp3')
    
        
def main():
    run()
    
if __name__ == '__main__':
    main()