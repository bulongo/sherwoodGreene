import json 
from pathlib import Path
from django.shortcuts import render
from django.http import HttpResponse

APP_DIR = Path(__file__).resolve().parent
JSON_PATH = APP_DIR / "data" / "properties.json"

def index(request):
    with open(JSON_PATH,"r",encoding="utf-8") as file:
        houses = json.load(file)
    return render(request, "home.html",{"houses":houses})
