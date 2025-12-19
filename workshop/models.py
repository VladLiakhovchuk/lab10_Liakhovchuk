from django.db import models

# 1. Клієнти
class Client(models.Model):
    company_name = models.CharField(max_length=100, verbose_name="Назва компанії")
    account_number = models.CharField(max_length=20, blank=True, null=True, verbose_name="Рахунок")
    phone = models.CharField(max_length=20, verbose_name="Телефон")
    contact_person = models.CharField(max_length=100, blank=True, null=True, verbose_name="Контактна особа")
    address = models.TextField(blank=True, null=True, verbose_name="Адреса")

    def __str__(self):
        return self.company_name  # Щоб замість ID показувалась назва

    class Meta:
        verbose_name = "Клієнт"
        verbose_name_plural = "Клієнти"

# 2. Автомобілі
class Car(models.Model):
    MODELS_CHOICES = [
        ('Fiesta', 'Fiesta'),
        ('Focus', 'Focus'),
        ('Fusion', 'Fusion'),
        ('Mondeo', 'Mondeo'),
    ]
    model = models.CharField(max_length=50, choices=MODELS_CHOICES, verbose_name="Марка")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Вартість авто")
    client = models.ForeignKey(Client, on_delete=models.CASCADE, verbose_name="Власник")

    def __str__(self):
        return f"{self.model} ({self.client.company_name})" # Заміна зовнішнього ключа змістовим значенням

    class Meta:
        verbose_name = "Автомобіль"
        verbose_name_plural = "Автомобілі"

# 3. Ремонти
class Repair(models.Model):
    TYPES_CHOICES = [
        ('Warranty', 'Гарантійний'),
        ('Planned', 'Плановий'),
        ('Capital', 'Капітальний'),
    ]
    start_date = models.DateField(verbose_name="Дата початку")
    car = models.ForeignKey(Car, on_delete=models.CASCADE, verbose_name="Автомобіль")
    repair_type = models.CharField(max_length=50, choices=TYPES_CHOICES, verbose_name="Тип ремонту")
    hourly_rate = models.DecimalField(max_digits=10, decimal_places=2, default=500.00, verbose_name="Вартість години")
    discount = models.IntegerField(default=0, verbose_name="Знижка %") # Обмеження зробимо в адмінці або формі
    hours_needed = models.DecimalField(max_digits=5, decimal_places=2, verbose_name="Витрачено годин")

    def __str__(self):
        return f"Ремонт {self.car} від {self.start_date}"

    class Meta:
        verbose_name = "Ремонт"
        verbose_name_plural = "Ремонти"