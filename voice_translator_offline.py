import pyttsx3
from googletrans import Translator
import sounddevice as sd
import numpy as np
import whisper
import warnings
import threading
import time

# Suppress FP16 warning
warnings.filterwarnings("ignore", message="FP16 is not supported on CPU")

class VoiceTranslator:
    def __init__(self):
        print("Loading...")
        self.whisper_model = whisper.load_model("base")
        self.translator = Translator()
        self.tts = pyttsx3.init()
        self.target_language = 'fr'
        self.sample_rate = 16000
        self.is_recording = False
        self.silence_threshold = 0.01
        self.silence_duration = 1.5
        print("Ready")
        
    def detect_voice_activity(self, audio_chunk):
        """Detect if there is voice activity"""
        return np.mean(np.abs(audio_chunk)) > self.silence_threshold
    
    def record_with_vad(self):
        """Record until silence detection"""
        print("Speak now... (automatic stop)")
        
        audio_buffer = []
        silence_counter = 0
        chunk_size = int(0.1 * self.sample_rate)  # 100ms chunks
        
        with sd.InputStream(samplerate=self.sample_rate, channels=1, dtype=np.float32) as stream:
            while True:
                chunk, _ = stream.read(chunk_size)
                chunk = chunk.flatten()
                
                if self.detect_voice_activity(chunk):
                    audio_buffer.append(chunk)
                    silence_counter = 0
                else:
                    if len(audio_buffer) > 0:  # Only if we already recorded
                        silence_counter += 1
                        audio_buffer.append(chunk)
                        
                        # Stop after silence
                        if silence_counter > (self.silence_duration / 0.1):
                            break
        
        if audio_buffer:
            print("Recording finished")
            return np.concatenate(audio_buffer)
        return np.array([])
    
    def audio_to_text(self, audio_data):
        """Speech recognition"""
        if len(audio_data) == 0:
            return ""
        try:
            result = self.whisper_model.transcribe(audio_data)
            return result["text"].strip()
        except:
            return ""
    
    def translate_and_speak(self, text):
        """Translate and speak"""
        if not text:
            return
            
        print(f"Text: {text}")
        
        translated = self.translator.translate(text, dest=self.target_language)
        print(f"Translation: {translated.text}")
        
        self.tts.say(translated.text)
        self.tts.runAndWait()
    
    def start_continuous(self):
        """Continuous mode - speak whenever you want"""
        print(f"Continuous mode to {self.target_language}")
        print("Speak whenever you want. Ctrl+C to stop.")
        
        try:
            while True:
                audio = self.record_with_vad()
                if len(audio) > 0:
                    text = self.audio_to_text(audio)
                    if text:
                        self.translate_and_speak(text)
                time.sleep(0.1)
        except KeyboardInterrupt:
            print("\nStopped")
    
    def set_language(self, lang):
        self.target_language = lang
        print(f"Language: {lang}")

if __name__ == "__main__":
    translator = VoiceTranslator()
    
    print("=== VOICE TRANSLATOR ===")
    print("start | lang fr/en/zh | quit")
    
    while True:
        cmd = input("\nCommand: ").strip().lower()
        
        if cmd == 'start':
            translator.start_continuous()
        elif cmd.startswith('lang '):
            translator.set_language(cmd.split(' ')[1])
        elif cmd == 'quit':
            break