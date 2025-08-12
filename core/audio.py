import openai
import pyaudio
import wave
from pydub import AudioSegment
import whisper



class AudioRecorder:
    # Configuración de la grabación
    FORMAT = pyaudio.paInt16
    CHANNELS = 1
    RATE = 44100
    CHUNK = 1024
    audio = 0
    stream = 0
    frames = []

    def __init__(self, output_filename):
        self.output_filename = output_filename
        #self.stopRecorder(output_filename)

    def detectMicrophone(self):
        # Inicializar PyAudio
        self.audio = pyaudio.PyAudio()

        # Obtener el índice del dispositivo de entrada del micrófono
        device_index = None
        for i in range(self.audio.get_device_count()):
            device_info = self.audio.get_device_info_by_index(i)
            if device_info["maxInputChannels"] > 0:
                print("Dispositivo de entrada del micrófono encontrado en el índice:", i)
                device_index = i
                break

        if device_index is None:
            raise ValueError("No se encontró ningún dispositivo de entrada del micrófono.")

        # Configurar la transmisión de audio
        self.stream = self.audio.open(format=self.FORMAT,
                                 channels=self.CHANNELS,
                                 rate=self.RATE,
                                 input=True,
                                 frames_per_buffer=self.CHUNK,
                                 input_device_index=device_index)


    def start(self):
        self.detectMicrophone()
        print("Escuchando...")

        self.frames = []

        # Detectar voz y grabar audio hasta que se cumpla una condición
        silence_threshold = 100  # Umbral de silencio
        silence_counter = 0
        RECORD_SECONDS = 0
        while True:
            data = self.stream.read(self.CHUNK)
            self.frames.append(data)
            audio_data = wave.struct.unpack("%dh" % (len(data) // 2), data)  # Desempaquetar los datos de audio

            # Comprobar si se detecta voz
            if max(audio_data) > silence_threshold:
                silence_counter = 0
            else:
                silence_counter += 1

            # Incrementar la duración de la grabación si se supera el umbral de silencio
            if silence_counter > int(self.RATE / self.CHUNK * RECORD_SECONDS):
                RECORD_SECONDS += 1

            # Detener la grabación si se cumple una condición (por ejemplo, grabar durante 5 segundos)
            if RECORD_SECONDS >= 3:
                break
        self.stopRecorder()
                    
        
    def stopRecorder(self):
        if self.stream is None:
            print("No hay grabación en curso.")
            return

        print("Grabación finalizada.")

        # Detener la transmisión de audio y cerrar PyAudio
        self.stream.stop_stream()
        self.stream.close()
        #self.audio.terminate()


        # TODO: Es muy lento este codigo hay que cambier esta parte del codigo por un codigo mas rapido
        # Convertir los datos de audio grabados en formato WAV a formato MP3
        audio_data = b"".join(self.frames)
        audio_segment = AudioSegment(
            data=audio_data,
            sample_width=self.audio.get_sample_size(self.FORMAT),
            frame_rate=self.RATE,
            channels=self.CHANNELS
        )
        
        # Guardar la grabación en un archivo MP3
        audio_segment.export(self.output_filename, format='mp3')

        print(f"Grabación guardada en {self.output_filename}")
        
        
        
    def startNewRecording(self, output_filename):
            self.output_filename = output_filename
            self.start()
            
            
def transcribe_text(path):
    model = whisper.load_model("base")
    result = model.transcribe(path)
    print(result["text"])
    return result["text"]



#Convertir audio en texto
class Transcriber:
    def __init__(self):
        pass
        
    #Siempre guarda y lee del archivo audio.mp3
    #Utiliza whisper en la nube :) puedes cambiarlo por una impl local
    def transcribe(self, audio):
        audio_file= open(audio, "rb")
        transcript = openai.Audio.transcribe("whisper-1", audio_file)
        return transcript.text