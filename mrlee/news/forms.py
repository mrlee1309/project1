from .models import Artiles,breaches,records
from django.forms import ModelForm, TextInput, DateTimeInput, Textarea

class ArticlesFrorm(ModelForm):
    class Meta:
        model = Artiles
        fields = ['title','anons','full_text','data']
    widgets = {
        "title": TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Название статьи'
        }),
        "anons": TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Анонс статьи'
        }),
        "data": DateTimeInput(attrs={
            'class': 'form-control',
            'placeholder': 'Дата статьи'
        }),
        "full_text": Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Текст статьи'
        })
    }
class breachForm(ModelForm):
    class Meta:
        model = breaches
        fields = ['breach_id','breach_name','breach_date','description','source','record_count']
class recordForm(ModelForm):
    class Meta:
        model = records
        fields = ['record_id','breach_id','email','username','phone','password','hash','domain','source_dataset']