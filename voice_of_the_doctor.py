import os
import subprocess
import platform
import shutil
from gtts import gTTS

def text_to_speech_with_gtts(input_text, output_filepath):
  language = 'en'
  audioobj = gTTS(
    text=input_text,
    lang=language,
    slow=False
  )
  audioobj.save(output_filepath)
  
  return output_filepath

input_text = "Hello, Sagar here!"
import elevenlabs
from elevenlabs.client import ElevenLabs
from elevenlabs import save 
from dotenv import load_dotenv

load_dotenv()

ELEVENLABS_API_KEY=os.environ.get("ELEVENLABS_API_KEY")

def text_to_speech_with_elevenlabs(input_text, output_filepath):
  client = ElevenLabs(
    api_key=ELEVENLABS_API_KEY
)

  audio = client.text_to_speech.convert(
      text=input_text,
    voice_id="JBFqnCBsd6RMkjVDRZzb",
      model_id="eleven_multilingual_v2",
      output_format="mp3_44100_128",
  )

  save(audio, output_filepath)
  print("✅ Audio saved as 'elevenlabs_output.mp3'")
  
  
  return output_filepath 
