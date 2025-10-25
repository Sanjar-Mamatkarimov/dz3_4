from django.db import models

# Create your models here.
class SiteInfo(models.Model):
    titel = models.CharField(max_length=100,verbose_name="Название сайта")
    description_site = models.TextField(verbose_name="Описание")
    logo_site = models.ImageField(upload_to = "logo/",verbose_name="Логотип сайта")
    number_site = models.CharField(max_length=15,verbose_name="Номер телефона")
    email_site = models.EmailField(verbose_name="Электронная почта")
    locate = models.TextField(verbose_name="местоположение")

    def __str__(self):
        return self.title

    class Meta:
        verbose_name="Информация"
        verbose_name_plural = "Информация"