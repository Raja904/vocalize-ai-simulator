import pyttsx3
import multiprocessing
import time
import re

def speak_text(text):
    """Function to be executed in a separate process."""
    try:
        # Initialize engine inside the process
        engine = pyttsx3.init()
        
        # Configure voice settings
        engine.setProperty('rate', 170)    # Speed of speech
        engine.setProperty('volume', 0.9)  # Volume level (0.0 to 1.0)
        
        # Split into lines
        lines = text.split('\n')
        
        # Filter for AI dialogue only
        ai_lines = []
        for line in lines:
            line = line.strip()
            # Catching various Agent label formats including bolded **AI Agent:**
            if re.search(r'agent:', line, re.IGNORECASE):
                # Strip everything before the speech content
                speech = re.sub(r'^.*?agent:\s*', '', line, flags=re.IGNORECASE)
                # Cleanup asterisks and surrounding whitespace
                speech = speech.replace('*', '').strip()
                if speech:
                    ai_lines.append(speech)
        
        # Execution loop
        for i, speech in enumerate(ai_lines):
            engine.say(speech)
            engine.runAndWait()
            
            # 5-second silence between AI turns
            if i < len(ai_lines) - 1:
                time.sleep(5)
                
        engine.stop()
    except Exception as e:
        # We use print here as it goes to the terminal for the developer to see
        print(f"TTS Process Error: {e}")

class TTSController:
    """Manages the multiprocessing voice playback."""
    
    @staticmethod
    def start_speaking(text):
        """Starts a new speech process, automatically stopping any previous one."""
        p = multiprocessing.Process(target=speak_text, args=(text,))
        p.start()
        return p

    @staticmethod
    def stop_speaking(process):
        """Terminates the speech process immediately."""
        if process and process.is_alive():
            process.terminate()
            process.join()  # Final cleanup
