from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название категории")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"


class Application(models.Model):
    STATUS_CHOICES = [
        ('new', 'Новая'),
        ('in_progress', 'Принято в работу'),
        ('done', 'Выполнено'),
    ]

    title = models.CharField(max_length=200, verbose_name="Название")
    description = models.TextField(verbose_name="Описание")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, verbose_name="Категория")
    #ЗАМЕНИТЬ НА ImageField
    photo = models.CharField(max_length=255, blank=True, null=True, verbose_name="Ссылка на фото")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new', verbose_name="Статус")
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Пользователь")
    
    # Поля для администратора (смена статуса)
    comment = models.TextField(blank=True, null=True, verbose_name="Комментарий админа")
    #ЗАМЕНИТЬ НА ImageField
    design_image = models.CharField(max_length=255, blank=True, null=True, verbose_name="Ссылка на дизайн")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = "Заявка"
        verbose_name_plural = "Заявки"