from typing import Literal
from google import genai
from pydantic import BaseModel
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login
from django.shortcuts import render,redirect
#from django.http import HttpResponse
from django.http import JsonResponse
from.models import CommandHistory
from enum import Enum
from django.core.paginator import Paginator



import time
import speech_recognition as sr
import pyttsx3
import os
import webbrowser


class AIServiceError(Exception):
    pass

@login_required 
def listen(request):
    if request.method != 'POST':
        return JsonResponse({"error": "POST request required."}, status=405)
    recognizer = sr.Recognizer()
    engine = pyttsx3.init()

    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=1)
        try:
            print("Listening...")
            audio = recognizer.listen(source, timeout=5)
            query = recognizer.recognize_google(audio, language='en-in').strip()
            if not query:
                return JsonResponse({"error": 'Please say something.'}, status=400)
            try:
                action=process_command(query)
            except AIServiceError:
                return JsonResponse({'error': 'AI service Currently Unavailable.'},status=503)
            engine.say(f"You said: {query}")
            engine.runAndWait()
            CommandHistory.objects.create(user=request.user, command=query, action=action,)
            messages = {
    'OPEN_YOUTUBE': 'Opening YouTube...',
    'OPEN_SPOTIFY': 'Opening Spotify...',
    'OPEN_INSTAGRAM': 'Opening Instagram...',
    'OPEN_WHATSAPP': 'Opening WhatsApp...',
    'UNKNOWN': 'Command not recognized.'
}
            return JsonResponse({"response": query,"action":action,"message": messages[action]})  # Send JSON response to frontend

        
        except sr.WaitTimeoutError:
            return JsonResponse({"error": 'No Speech Detected.'},status=400)
        except sr.UnknownValueError:
            return JsonResponse({"error": "Could not understand audio."},status=400)
        except sr.RequestError:
            return JsonResponse({"error": "Error connecting to speech API."},status=503)
        

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('Home')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})
    return render(request, 'login.html')

@login_required
def home(request):
    return render(request, 'index.html')
@login_required
def history(request):
    commands=CommandHistory.objects.filter(user=request.user).order_by('-created_at')
    action_filter=request.GET.get('action',"").strip()
    if action_filter:
        commands=commands.filter(action=action_filter)
    paginator=Paginator(commands,15)
    page_number=request.GET.get('page')
    page_obj=paginator.get_page(page_number)
    return render(request,'history.html',{'commands':page_obj.object_list,'action_filter':action_filter,'page_obj':page_obj})

                    

def process_command(query):
    start_time = time.perf_counter()

    query = query.lower().strip()
    words = query.split()
    command_keywords = ['open', 'launch', 'start', 'play']

    if any(word in words for word in command_keywords) and 'youtube' in query:
        action = 'OPEN_YOUTUBE'
    elif any(word in words for word in command_keywords) and 'spotify' in query:
        action = 'OPEN_SPOTIFY'
    elif any(word in words for word in command_keywords) and 'instagram' in query:
        action = 'OPEN_INSTAGRAM'
    elif any(word in words for word in command_keywords) and 'whatsapp' in query:
        action = 'OPEN_WHATSAPP'
    else:
        action = ai_process_command(query)

    elapsed = time.perf_counter() - start_time
    print(f"Command processing time: {elapsed:.3f} seconds")

    return action
class Action(str,Enum):
    OPEN_SPOTIFY = "OPEN_SPOTIFY"
    OPEN_YOUTUBE = "OPEN_YOUTUBE"
    OPEN_WHATSAPP = "OPEN_WHATSAPP"
    OPEN_INSTAGRAM = "OPEN_INSTAGRAM"
    UNKNOWN = "UNKNOWN"
class Result(BaseModel):
    action: Action

    
def ai_process_command(query):
    

    try:
        client = genai.Client(
            api_key=os.getenv("GEMINI_API_KEY")
        )

        ai_start = time.perf_counter()

        interaction = client.interactions.create(
            model="gemini-3.5-flash-lite",

            generation_config={
                "thinking_level": "minimal"
            },

            system_instruction="""
            You classify commands for a web assistant.

            OPEN_SPOTIFY:
            - Spotify
            - music
            - songs
            - music streaming

            OPEN_YOUTUBE:
            - YouTube
            - watching videos or movies
            - video platform

            OPEN_WHATSAPP:
            - WhatsApp
            - messaging
            - chatting
            - video calls

            OPEN_INSTAGRAM:
            - Instagram
            - posting or viewing photos
            - posting pictures
            - photo-sharing social media

            UNKNOWN:
            - anything that does not clearly match one of the four services.

            Return only the structured action.
            """,

            input=query,

            response_format={
                "type": "text",
                "mime_type": "application/json",
                "schema": Result.model_json_schema()
            },
        )

        ai_elapsed = time.perf_counter() - ai_start
        print(f"Gemini API time: {ai_elapsed:.3f} seconds")

        result = Result.model_validate_json(
            interaction.output_text
        )

        return result.action.value 

        

    except Exception as e:
        print("Gemini error:", e)
        raise AIServiceError("AI service Failed.")

@login_required
def command(request):
    if request.method == 'POST':
        query=request.POST.get('command','').strip()
        if not query:
            return JsonResponse({'error': 'Command Not Provided.'},status=400)
        if len(query)>255:
            return JsonResponse({'error': 'Command Too Long.'},status=400)
        try:
            action=process_command(query)
        except AIServiceError:
            return JsonResponse({'error': 'AI service Currently Unavailable.'},status=503)
        CommandHistory.objects.create(user=request.user, command=query, action=action)
        messages={'OPEN_YOUTUBE':'Opening YouTube...','OPEN_SPOTIFY':'Opening Spotify...',
                  'OPEN_INSTAGRAM':'Opening Instagram...','OPEN_WHATSAPP':'Opening WhatsApp...',
                  'UNKNOWN':'Command not recognized.'}
        return JsonResponse({'response': query, 'action': action, 'message': messages[action]})
    return JsonResponse({'error': 'POST request required.'},status=405)



