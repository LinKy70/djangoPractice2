from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic.edit import CreateView, DeleteView
from .forms import UserRegisterForm, ApplicationForm
from .models import Application
from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin

# Create your views here.

def index(request):
    return render(request, 'design/index.html')

class UserRegisterView(CreateView):
    form_class = UserRegisterForm
    template_name = 'design/register.html'
    success_url = reverse_lazy('index') # После регистрации кидаем на главную

    # Переопределяем метод, чтобы сохранить пароль и склеить отчество
    def form_valid(self, form):
        user = form.save(commit=False)
        
        # Склеиваем имя и отчество
        patronymic = form.cleaned_data.get('patronymic', '')
        if patronymic:
            user.first_name = f"{user.first_name} {patronymic}"
            
        # Устанавливаем пароль
        user.set_password(form.cleaned_data['password'])
        user.save()
        
        # Возвращаем стандартное поведение (редирект на success_url)
        return super().form_valid(form)

class ApplicationCreateView(LoginRequiredMixin, CreateView):
    model = Application
    form_class = ApplicationForm
    template_name = 'design/application_form.html'
    success_url = reverse_lazy('profile')

    def form_valid(self, form):
        form.instance.user = self.request.user
        form.instance.status = 'new'
        
        return super().form_valid(form)

class ProfileView(LoginRequiredMixin, ListView):
    model = Application
    template_name = 'design/profile.html'
    context_object_name = 'applications'

    def get_queryset(self):
        queryset = Application.objects.filter(user=self.request.user).order_by('-created_at')
        
        status_filter = self.request.GET.get('status')
        if status_filter:
            queryset = queryset.filter(status=status_filter)
            
        return queryset

class ApplicationDeleteView(LoginRequiredMixin, DeleteView):
    model = Application
    template_name = 'design/application_confirm_delete.html'
    success_url = reverse_lazy('profile')
    
    def get_queryset(self):
        return Application.objects.filter(user=self.request.user, status='new')

class ApplicationListView(ListView):
    model = Application
    template_name = 'design/index.html'
    context_object_name = 'done_apps'

    def get_queryset(self):
        return Application.objects.all().order_by('-created_at')[:4]

    def get_context_data(self, **kwargs):  # <--- ДОБАВИТЬ СЧЕТЧИК
        context = super().get_context_data(**kwargs)
        context['in_progress_count'] = Application.objects.filter(status='in_progress').count()
        return context
