from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator



class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Kategoriyalar")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Yaratilgan vaqti")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Tahrirlangan vaqti")
    
    
    class Meta:
        verbose_name = "Kategoriya"
        verbose_name_plural = "Kategoriyalar"
    
    
    def __str__(self):
        return self.name
    
    

class Brand(models.Model):
    name = models.CharField(max_length=100, verbose_name="Brendlar", unique=True)
    
    
    class Meta:
        verbose_name = "Brend"
        verbose_name_plural = "Brendlar"
    
    
    def __str__(self):
        return self.name



class Computer(models.Model):
    name = models.CharField(verbose_name="Nomi", max_length=123)
    price = models.DecimalField(verbose_name="Narxi", max_digits=12, decimal_places=2)
    desc = models.TextField(verbose_name="Ma'lumotlar")
    image = models.ImageField(verbose_name="Rasmi", upload_to="computers/", blank=True, null=True)
    category = models.ForeignKey(to=Category, verbose_name="Kategoriyalar", on_delete = models.CASCADE)
    brand = models.ForeignKey(to=Brand, verbose_name="Brend", on_delete=models.CASCADE)
    cpu = models.CharField(max_length=100, verbose_name="Protsessor (CPU)")
    ram = models.IntegerField(verbose_name="Tezkor xotira (RAM)")
    storage = models.CharField(max_length=100, verbose_name="Doimiy xotira (SSD/HDD)")
    gpu = models.CharField(max_length=100, verbose_name="Videokarta (GPU)")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Qo'shilgan vaqti")

    added_by = models.ForeignKey(to=User, verbose_name="Qo'shgan foydalanuvchi", on_delete=models.SET_NULL, null=True)
    
    
    class Meta:
        verbose_name = "Kompyuter"
        verbose_name_plural = "Kompyuterlar"
        ordering = ['-created_at']
    
    
    def __str__(self):
        return f"{self.brand.name} {self.name}"
    
    
    
class Comment(models.Model):
    user = models.ForeignKey(to=User, verbose_name="Foydalanuvchi", on_delete=models.CASCADE)
    computer = models.ForeignKey(to=Computer, verbose_name="Kompyuter", on_delete=models.CASCADE)
    text = models.TextField(verbose_name="Komentariya")
    raiting = models.IntegerField(verbose_name="Baholash", validators=[MinValueValidator(0), MaxValueValidator(5)])
    created_at = models.DateTimeField(verbose_name="Yozilgan sanasi", auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Tahrirlangan vaqti")
    
    
    class Meta:
        verbose_name = "Koment"
        verbose_name_plural = "Komentariyalar"
        ordering = ["-created_at"]
        
        
    def __str__(self):
        return f"{self.user.username} - {self.computer.name} uchun izoh"