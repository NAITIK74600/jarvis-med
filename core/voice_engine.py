import speech_recognition as sr
import threading
import time
import json
import os
from dotenv import load_dotenv

try:
    import vosk
    from vosk import Model, KaldiRecognizer
except ImportError:
    print("Vosk library not found. Please install it with 'pip install vosk'")
    vosk = None
    Model = None
    KaldiRecognizer = None

try:
    import winsound
except ImportError:
    winsound = None

from core.tts import tts_speak
from core.speaker_identification import speaker_identifier, identify_speaker

# --- Recognizer Setup ---
try:
    recognizer = sr.Recognizer()
    recognizer.pause_threshold = 0.6  # Faster response - reduced from 1.0 to 0.6
    recognizer.energy_threshold = 800  # More sensitive - reduced from 1000 to 800
    recognizer.dynamic_energy_threshold = True # Adapts to noise
    recognizer.phrase_threshold = 0.3  # Faster phrase detection
    recognizer.non_speaking_duration = 0.5  # Quick silence detection
except Exception as e:
    print(f"Error initializing speech recognizer: {e}")
    recognizer = None

# --- Global flags ---
stop_speaking_flag = threading.Event()
_is_speaking = threading.Event()
_speech_lock = threading.Lock()  # Prevent simultaneous speech

# --- VOSK Model Cache (avoid reloading) ---
_vosk_model_cache = {}
_vosk_recognizer_cache = {}


def calibrate_microphone():
    if not recognizer:
        return
    print("Calibrating microphone for ambient noise... Please be quiet for a moment.")
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=2)
    print("Calibration complete.")


# Calibrate on startup
calibrate_microphone()


def speak(text_to_speak, bypass_interrupt=False):
    print(f"[SPEAK] Attempting to speak: {text_to_speak[:50]}...")
    
    # CRITICAL: Use lock to prevent echo/simultaneous speech
    with _speech_lock:
        # Check if already speaking
        if _is_speaking.is_set():
            print("[SPEAK] Already speaking, skipping to prevent echo")
            return
            
        stop_speaking_flag.clear()
        _is_speaking.set()
        
        try:
            if os.getenv('DEBUG_TTS_BEEP', 'false').strip().lower() in {'1','true','yes','on'} and winsound:
                try:
                    winsound.Beep(880, 120)
                except Exception:
                    pass
            tts_speak(text_to_speak)
            if os.getenv('DEBUG_TTS_BEEP', 'false').strip().lower() in {'1','true','yes','on'} and winsound:
                try:
                    winsound.Beep(660, 120)
                except Exception:
                    pass
            print("[SPEAK] Speech completed.")
        except Exception as e:
            print(f"[SPEAK] ERROR during speech: {e}")
            import traceback
            traceback.print_exc()
        finally:
            _is_speaking.clear()
            if not bypass_interrupt and stop_speaking_flag.is_set():
                print("Speech was interrupted by the user.")


def listen(model_path=None):
    """Listen for user input with Google Speech Recognition (primary) and VOSK fallback."""
    if not recognizer:
        print("Listen (no recognizer): Please enter command manually.")
        return input("> ")

    # Avoid capturing our own TTS
    wait_start = time.time()
    while _is_speaking.is_set() and (time.time() - wait_start) < 5:
        time.sleep(0.05)

    time.sleep(0.2)

    with sr.Microphone() as source:
        print("Listening...")
        try:
            # Optimized for faster response - reduced timeout, increased phrase limit
            audio = recognizer.listen(source, timeout=3, phrase_time_limit=10)
            
            # PRIMARY: Try Google Speech Recognition FIRST (much better for Hindi/Hinglish)
            try:
                if not recognizer:
                    raise Exception("Speech recognizer not available.")
                
                # Try English-US first for better Hinglish support, then Hindi as fallback
                try:
                    query = recognizer.recognize_google(audio, language="en-US")
                except (sr.UnknownValueError, sr.RequestError):
                    # If English recognition fails, try Hindi (will give romanized output)
                    try:
                        query = recognizer.recognize_google(audio, language="en-IN")
                    except:
                        query = recognizer.recognize_google(audio, language="hi-IN")
                query = str(query)
                
                # Identify speaker
                speaker_name, gender = identify_speaker(query, audio)
                
                # Format output with speaker info
                if speaker_name != "Naitik":
                    gender_icon = "👩" if gender == "female" else "👨"
                    print(f"✓ {gender_icon} [{speaker_name}] said: {query}")
                else:
                    print(f"✓ User said: {query}")
                
                return query.lower()
            
            except sr.RequestError as e:
                # Internet connection issue - try VOSK fallback silently
                pass  # Will fall through to VOSK code below
            
            except sr.UnknownValueError:
                # Google couldn't understand - silent, will try VOSK
                pass  # Will fall through to VOSK code below
            
            # FALLBACK: Use VOSK only if Google failed
            if vosk and Model and KaldiRecognizer:
                # Try to find VOSK model automatically if not provided
                if not model_path:
                    # Auto-detect VOSK model in standard location
                    possible_paths = [
                        "models/vosk-model-small-hi-0.22",
                        "h:/jarvis2.0/jarvis/models/vosk-model-small-hi-0.22",
                        os.path.join(os.getcwd(), "models", "vosk-model-small-hi-0.22")
                    ]
                    for path in possible_paths:
                        if os.path.exists(path):
                            model_path = path
                            break
                
                if model_path and os.path.exists(model_path):
                    try:
                        # Use cached model if available
                        if model_path not in _vosk_model_cache:
                            print(f"[VOSK] Loading model...")
                            _vosk_model_cache[model_path] = Model(model_path)
                            print("[VOSK] Model ready.")
                        
                        vosk_model = _vosk_model_cache[model_path]
                        
                        # Create recognizer (reuse if same model)
                        cache_key = f"{model_path}_16000"
                        if cache_key not in _vosk_recognizer_cache:
                            _vosk_recognizer_cache[cache_key] = KaldiRecognizer(vosk_model, 16000)
                        
                        rec = _vosk_recognizer_cache[cache_key]
                        rec.AcceptWaveform(audio.get_raw_data(convert_rate=16000, convert_width=2))
                        result = json.loads(rec.FinalResult())
                        query = result.get('text', '')
                        if query:
                            # Transliterate Hindi to Hinglish (romanized)
                            query_hinglish = transliterate_to_hinglish(query)
                            
                            # Identify speaker
                            speaker_name, gender = identify_speaker(query_hinglish, audio)
                            
                            if speaker_name != "Naitik":
                                gender_icon = "👩" if gender == "female" else "👨"
                                print(f"✓ {gender_icon} [{speaker_name}] said (offline): {query_hinglish}")
                            else:
                                print(f"✓ User said (offline): {query_hinglish}")
                            
                            return query_hinglish.lower()
                        else:
                            # Silent - just return empty, no warning spam
                            return ""
                    except Exception as vosk_error:
                        print(f"✗ Offline recognition failed: {vosk_error}")
                        return ""
                else:
                    print("✗ No offline model. Check internet connection.")
                    return ""
            else:
                print("✗ VOSK not available. Please install: pip install vosk")
                return ""

        except sr.WaitTimeoutError:
            print("⏱ Listening timeout - no speech detected")
            return ""
        except Exception as e:
            print(f"✗ Error during listening: {e}")
            import traceback
            traceback.print_exc()
            return ""


def transliterate_to_hinglish(hindi_text: str) -> str:
    """Convert Devanagari script to romanized Hinglish with better accuracy."""
    
    # Comprehensive transliteration map
    transliteration_map = {
        # Vowels
        'अ': 'a', 'आ': 'aa', 'इ': 'i', 'ई': 'ee', 'उ': 'u', 'ऊ': 'oo', 
        'ऋ': 'ri', 'ए': 'e', 'ऐ': 'ai', 'ओ': 'o', 'औ': 'au',
        
        # Consonants
        'क': 'ka', 'ख': 'kha', 'ग': 'ga', 'घ': 'gha', 'ङ': 'nga',
        'च': 'cha', 'छ': 'chha', 'ज': 'ja', 'झ': 'jha', 'ञ': 'nya',
        'ट': 'ta', 'ठ': 'tha', 'ड': 'da', 'ढ': 'dha', 'ण': 'na',
        'त': 'ta', 'थ': 'tha', 'द': 'da', 'ध': 'dha', 'न': 'na',
        'प': 'pa', 'फ': 'pha', 'ब': 'ba', 'भ': 'bha', 'म': 'ma',
        'य': 'ya', 'र': 'ra', 'ल': 'la', 'व': 'va', 'श': 'sha', 
        'ष': 'sha', 'स': 'sa', 'ह': 'ha',
        
        # Vowel signs (matra)
        'ा': 'aa', 'ि': 'i', 'ी': 'ee', 'ु': 'u', 'ू': 'oo', 
        'ृ': 'ri', 'े': 'e', 'ै': 'ai', 'ो': 'o', 'ौ': 'au',
        
        # Other signs
        'ं': 'n', 'ः': 'h', '्': '', 'ँ': 'n',
        
        # Halant combinations (consonant clusters)
        'क्': 'k', 'ख्': 'kh', 'ग्': 'g', 'घ्': 'gh',
        'च्': 'ch', 'छ्': 'chh', 'ज्': 'j', 'झ्': 'jh',
        'ट्': 't', 'ठ्': 'th', 'ड्': 'd', 'ढ्': 'dh',
        'त्': 't', 'थ्': 'th', 'द्': 'd', 'ध्': 'dh', 'न्': 'n',
        'प्': 'p', 'फ्': 'ph', 'ब्': 'b', 'भ्': 'bh', 'म्': 'm',
        'य्': 'y', 'र्': 'r', 'ल्': 'l', 'व्': 'v', 
        'श्': 'sh', 'ष्': 'sh', 'स्': 's', 'ह्': 'h',
        
        # Common combinations
        'क्ष': 'ksha', 'त्र': 'tra', 'ज्ञ': 'gya', 'श्र': 'shra',
        
        # Punctuation and spaces
        ' ': ' ', '।': '.', '?': '?', '!': '!', ',': ',',
        '.': '.', '-': '-', '(': '(', ')': ')', 
        '०': '0', '१': '1', '२': '2', '३': '3', '४': '4',
        '५': '5', '६': '6', '७': '7', '८': '8', '९': '9'
    }
    
    # Process character by character
    result = []
    i = 0
    while i < len(hindi_text):
        # Try 2-character combinations first
        if i + 1 < len(hindi_text):
            two_char = hindi_text[i:i+2]
            if two_char in transliteration_map:
                result.append(transliteration_map[two_char])
                i += 2
                continue
        
        # Then single character
        char = hindi_text[i]
        result.append(transliteration_map.get(char, char))
        i += 1
    
    # Join and clean up
    transliterated = ''.join(result)
    
    # Remove extra spaces and clean up
    transliterated = ' '.join(transliterated.split())
    
    # Common word replacements for better understanding
    word_map = {
        'apne': 'apne',
        'oopr': 'upar',
        'dॉkyoomenteshn': 'documentation',
        'bna': 'bana',
        'banao': 'banao',
        'kro': 'karo',
        'krde': 'karde',
        'bnao': 'banao',
        'dॉkयyooमmेनteशhn': 'documentation',
        'jagne': 'jarvis',
        'jaarvis': 'jarvis',
        'jaravis': 'jarvis'
    }
    
    # Replace whole words
    words = transliterated.split()
    words = [word_map.get(word.lower(), word) for word in words]
    
    return ' '.join(words)

