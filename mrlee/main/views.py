from django.shortcuts import render
from django.http import HttpResponse
from news.forms import breachForm,recordForm
from news.models import breaches,records
from django.db.models import Q
import csv
import pandas as pd
from django import forms

# Create your views here.
def index(request):
    return render(request,'main/index.html')
def about(request):
    return render(request,'main/about.html')

class Csv_File_Upload(forms.Form):
    csv_file = forms.FileField()
def upload(request):
    return render(request,'main/upload_data.html')
def search(request):
    return render(request, 'main/search.html')
def search_results(request):
    query = request.GET.get('q')
    is_active = request.GET.get("active_only") == "on"
    results = []
    if query:
        if is_active:
            results = records.objects.filter(domain=query)
        else:
            results = records.objects.filter(Q(email=query)|Q(username=query)|Q(phone=query))
    return render(request,'main/result_view.html',{"results": results,"query":query})
