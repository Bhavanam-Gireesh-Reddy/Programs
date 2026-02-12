import os
import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime
import subprocess as sp
from ratelimit import limits, sleep_and_retry
import google.generativeai as genai
from translate import Translator
import vtk
import geocoder

# Configure Gemini API
os.environ["API_KEY"] = "AIzaSyB7D1QDYCZrXd-VmnC7N52EDl0D-Ntpd-w"  # Replace with your actual API key
genai.configure(api_key=os.environ["API_KEY"])
model = genai.GenerativeModel('gemini-1.5-flash')

# Paths for applications
paths = {
    'notepad': "C:\\Windows\\System32\\notepad.exe",
    'calculator': "C:\\Windows\\System32\\calc.exe",
    'files': "C:\\Windows\\explorer.exe",
    'control': "C:\\Windows\\System32\\control.exe",
}

# Initialize text-to-speech engine
engine = pyttsx3.init()

# Print available voices
voices = engine.getProperty('voices')
for i, voice in enumerate(voices):
    print(f"Voice {i}: {voice.name} ({voice.id}) - {voice.languages}")

# Mapping available voices
language_voice_map = {
    "en": voices[0].id if len(voices) > 0 else None,
    "es": voices[1].id if len(voices) > 1 else None,
    "fr": voices[2].id if len(voices) > 2 else None,
    "hi": voices[3].id if len(voices) > 3 else None,
    "te": voices[4].id if len(voices) > 4 else None
}

# Function to speak text in English
def speak(text):
    engine.setProperty('voice', language_voice_map["en"])  # Always use the English voice
    engine.say(text)
    engine.runAndWait()

# Function to listen for voice commands
def listen():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening for activation keyword...")
        while True:
            try:
                audio = r.listen(source)
                text = r.recognize_google(audio)
                if "hello giri" in text.lower():  # Replace "hello giri" with your preferred activation keyword
                    print("Activation keyword detected.")
                    speak("How can I assist you?")
                    return
            except sr.UnknownValueError:
                continue

# Function to listen for main commands
def listen_for_commands():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening for commands...")
        r.pause_threshold = 1
        audio = r.listen(source)
    try:
        text = r.recognize_google(audio)
        print("You Said:", text)
        return text.lower()
    except sr.UnknownValueError:
        print("Sorry, I didn't understand that.")
        return ""

# Function to greet the user
def greet():
    hour = int(datetime.datetime.now().hour)
    if hour >= 0 and hour < 12:
        speak("Good Morning!")
        print("Good Morning!")
    elif hour >= 12 and hour < 18:
        speak("Good Afternoon!")
        print("Good Afternoon!")
    else:
        speak("Good Evening!")
        print("Good Evening!")
    speak("How can I assist you?")
    print("How can I assist you?")

# Function to open applications
def open_application(app_name):
    if app_name in paths:
        sp.Popen(paths[app_name], shell=True)
        speak(f"Opening {app_name}")
    else:
        speak(f"Sorry, I don't have access to open {app_name}")

@sleep_and_retry
@limits(calls=1, period=2)  # Limit to 5 requests per second
# Function to translate text using the translate library
def translate_text(text, target_language="en"):
    try:
        translator = Translator(to_lang=target_language)
        translation = translator.translate(text)
        return translation
    except Exception as e:
        print(f"Translation error: {e}")
        return text

def save_response_to_file(response_text, filename="gemini_responses.txt"):
    try:
        desktop_path = os.path.join(os.path.expanduser("~"), "Desktop")
        full_file_path = os.path.join(desktop_path, filename)
        os.makedirs(desktop_path, exist_ok=True)
        with open(full_file_path, "a", encoding="utf-8") as file:
            file.write(response_text + "\n\n")
        print(f"Response saved to {full_file_path}")
    except Exception as e:
        print(f"Error saving response to file: {e}")

# Function to create and display a 3D chessboard
def create_chessboard():
    renderer = vtk.vtkRenderer()
    render_window = vtk.vtkRenderWindow()
    render_window.AddRenderer(renderer)
    render_window_interactor = vtk.vtkRenderWindowInteractor()
    render_window_interactor.SetRenderWindow(render_window)

    colors = vtk.vtkNamedColors()
    white_color = colors.GetColor3d("White")
    black_color = colors.GetColor3d("Black")

    for i in range(8):
        for j in range(8):
            square = vtk.vtkCubeSource()
            square.SetXLength(1)
            square.SetYLength(1)
            square.SetZLength(0.1)
            square.SetCenter(i, j, 0)
            mapper = vtk.vtkPolyDataMapper()
            mapper.SetInputConnection(square.GetOutputPort())
            actor = vtk.vtkActor()
            actor.SetMapper(mapper)
            if (i + j) % 2 == 0:
                actor.GetProperty().SetColor(white_color)
            else:
                actor.GetProperty().SetColor(black_color)
            renderer.AddActor(actor)

    camera = vtk.vtkCamera()
    camera.SetPosition(4, 4, 10)
    camera.SetFocalPoint(4, 4, 0)
    renderer.SetActiveCamera(camera)
    renderer.ResetCamera()
    renderer.SetBackground(colors.GetColor3d("DarkSlateGray"))
    render_window.Render()
    render_window_interactor.Start()

def get_current_location():
    try:
        g = geocoder.ip('me')
        if g.latlng:
            latitude, longitude = g.latlng
            location_info = geocoder.osm([latitude, longitude], method='reverse')
            if location_info.ok:
                address = location_info.address
                print(f"Current Location: {address}")
                return address
            else:
                print("Could not determine address from coordinates.")
                return "Unknown location"
        else:
            print("Could not retrieve location coordinates.")
            return "Unknown location"
    except Exception as e:
        print(f"Error getting location: {e}")
        return "Unknown location"


# Main function to handle voice commands and responses
def main():
    listen()  # Listen for activation keyword
    greet()
    output_language = "en"  # Default output language

    while True:
        text = listen_for_commands()
            #text = listen().lower()

        if "youtube" in text:
            webbrowser.open("https://www.youtube.com/")
            speak("Opening YouTube.")
        elif "tell me today's news" in text:
            webbrowser.open("https://news.google.com/")
            speak("Opening Google News.")
        elif "open chat gpt" in text:
            webbrowser.open("https://chat.openai.com/")
            speak("Opening ChatGPT.")
        elif "open google" in text:
            webbrowser.open("https://www.google.com/")
            speak("Opening Google.")
        elif "open mail 1" in text:
            webbrowser.open("https://mail.google.com/mail/u/0/#inbox")
            speak("Opening your primary Gmail inbox.")
        elif "open mail 2" in text:
            webbrowser.open("https://mail.google.com/mail/u/1/#inbox")
            speak("Opening your secondary Gmail inbox.")
        elif "open classrooms" in text:
            webbrowser.open("https://classroom.google.com/h")
            speak("Opening Google Classroom.")
        elif "open weather" in text:
            webbrowser.open("https://www.accuweather.com/en/us/santa-rosa/95401/weather-forecast/327139")
            speak("Opening weather forecast.")
        elif "open calculator" in text:
            open_application("calculator")
        elif "open notepad" in text:
            open_application("notepad")
        elif "open files" in text:
            open_application("files")
        elif "open control" in text:
            open_application("control")
        elif "where am i" in text or "what's my location" in text:
            location = get_current_location()
            speak(f"You are currently at {location}")
        elif "change language to english" in text:
            output_language = "en"
            speak("Output language set to English.")
        elif "change language to spanish" in text:
            output_language = "es"
            speak("Output language set to Spanish.")
        elif "change language to french" in text:
            output_language = "fr"
            speak("Output language set to French.")
        elif "change language to hindi" in text:
            output_language = "hi"
            speak("Output language set to Hindi.")
        elif "change language to telugu" in text:
            output_language = "te"
            speak("Output language set to Telugu.")
        elif "create chessboard" in text:
            speak("Creating a 3D chessboard.")
            create_chessboard()
        else:
            try:
                response = model.generate_content(text)
                if response.candidates and response.candidates[0].content:
                    response_text = response.candidates[0].content.parts[0].text  # Get the actual text from the response part
                    print(response_text)
                    translated_response = translate_text(response_text, target_language="en")
                    speak(translated_response)  # Always speak in English
                    save_response_to_file(translated_response)
                else:
                    print("The response does not contain valid content.")
                    speak("I'm sorry, I can't answer that question right now. Please try again.")
            except Exception as e:
                print(f"Error generating response: {e}")
                speak("There was an error processing your request.")
    

if __name__ == "__main__":
    main()
