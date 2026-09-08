from django.shortcuts import render
#from django.http import HttpResponse
from django.http import JsonResponse
import speech_recognition as sr
import pyttsx3
import os
import webbrowser

def listen(request):
    recognizer = sr.Recognizer()
    engine = pyttsx3.init()

    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=1)
        try:
            print("Listening...")
            audio = recognizer.listen(source, timeout=5)
            query = recognizer.recognize_google(audio, language='en-in')
            engine.say(f"You said: {query}")
            engine.runAndWait()
            # run task()
            
    
        

            return JsonResponse({"response": query})

            #return JsonResponse({"response": query})  # Send JSON response to frontend
        except sr.UnknownValueError:
            return JsonResponse({"response": "Could not understand audio."})
        except sr.RequestError:
            return JsonResponse({"response": "Error connecting to speech API."})


# Create your views here.
def home(request):  
    return render(request, 'index.html')

def run_task():
    pass



