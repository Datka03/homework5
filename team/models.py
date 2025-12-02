from django.db import models

# Create your models here.
class Settings(models.Model):
    title = models.CharField(
        max_length=250,
        verbose_name="Назввание сайта"
    )

    description = models.TextField(
        verbose_name="Описание сайта"
    )

    logo = models.ImageField(

        upload_to='lodo/',
        verbose_name="Логотип сайта",
        blank = True,
        null=True,    
    )

    phone = models.CharField(
        max_length=20,
        verbose_name="Номер телефона"
    )
    
    email = models.EmailField(
        verbose_name="Электронная почта"
    )

    address = models.CharField(
        max_length=110,
        verbose_name="Адресс"
    )

    class Meta:
        verbose_name = "Настройка сайта"
        verbose_name_plural = "Настройки сайта"

    def __str__(self):
        return self.title