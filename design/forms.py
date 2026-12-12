from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Application
import re

class UserRegisterForm(forms.ModelForm):
    patronymic = forms.CharField(label="Отчество", required=True)
    password = forms.CharField(widget=forms.PasswordInput, label="Пароль")
    repeat_password = forms.CharField(widget=forms.PasswordInput, label="Повтор пароля")
    agreement = forms.BooleanField(required=True, label="Согласие на обработку персональных данных")

    username = forms.CharField(label="Логин", help_text="")

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'username', 'email']
        labels = {
            'first_name': 'Имя',
            'last_name': 'Фамилия',
            'username': 'Логин',
            'email': 'Email',
        }

    def clean_first_name(self):
        name = self.cleaned_data.get('first_name')
        if not re.match(r'^[А-Яа-яЁё\s\-]+$', name):
            raise forms.ValidationError("Только кириллица, дефис и пробелы.")
        return name 

    def clean_last_name(self):
        last_name = self.cleaned_data.get('last_name')
        if not re.match(r'^[А-Яа-яЁё\s\-]+$', last_name):
            raise forms.ValidationError("Только кириллица, дефис и пробелы.")
        return last_name 
    
    def clean_patronymic(self):
        patronymic = self.cleaned_data.get('patronymic')
        if not re.match(r'^[А-Яа-яЁё\s\-]+$', patronymic):
            raise forms.ValidationError("Только кириллица, дефис и пробелы.")
        return patronymic 

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if not re.match(r'^[a-zA-Z\-]+$', username):
            raise forms.ValidationError("Только латиница и дефис")
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("Этот логин уже занят.")
            
        return username

    def clean_repeat_password(self):
        password = self.cleaned_data.get('password')
        repeat_password = self.cleaned_data.get('repeat_password')
        if password != repeat_password:
            raise forms.ValidationError("Повтор пароля не соответствует паролю")
            
        return repeat_password

class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ['title', 'description', 'category', 'photo']
        labels = {
            'title': 'Название',
            'description': 'Описание',
            'category': 'Категория',
            'photo': 'Фото помещения (до 2Мб)',
        }

        #УБРАТЬ КОММЕНТ КАК СКАЧАЮ ПИЛЛОУ
        # def clean_photo(self):
        # photo = self.cleaned_data.get('photo')
        # if photo:
        #     if photo.size > 2 * 1024 * 1024:
        #         raise forms.ValidationError("Файл не должен превышать 2Мб.")
        #     if not photo.name.lower().endswith(('.jpg', '.jpeg', '.png', '.bmp')):
        #         raise forms.ValidationError("Допустимые форматы: jpg, jpeg, png, bmp.")
        # return photo
        