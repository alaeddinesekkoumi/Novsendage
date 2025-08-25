from django.db import models  
from django.contrib.auth.models import User
from django.utils.crypto import get_random_string


class Hopp(models.Model):  # Définition du modèle Hopp
    
    QUESTION_TYPES = [
        ('single_choice', 'Choix unique'),
        ('multiple_choice', 'Choix multiples'),
        ('short_answer', 'Réponse courte')
    ]

    question = models.TextField()  
    option_one = models.CharField(max_length=30)  
    option_two = models.CharField(max_length=30)
    option_three = models.CharField(max_length=30)
    option_one_count = models.IntegerField(default=0)  
    option_two_count = models.IntegerField(default=0)
    option_three_count = models.IntegerField(default=0)
    multiple_choice = models.CharField(max_length=255, blank=True, null=True)  
    short_answer = models.CharField(max_length=255, blank=True, null=True) 
    question_type = models.CharField(max_length=20, choices=QUESTION_TYPES, default='single_choice') 
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='hopps', default=None)
    option_one_percentage = models.FloatField(default=0) 
    option_two_percentage = models.FloatField(default=0)  
    option_three_percentage = models.FloatField(default=0)
    # DATE = models.DateField(null=True, blank=True)  # Ajout du champ DATE

    def __str__(self):
        return self.question  

    @property
    def total(self):
        return self.option_one_count + self.option_two_count + self.option_three_count  

    def get_multiple_choices(self):
        if self.multiple_choice:
            return self.multiple_choice.split(',')  # Méthode pour obtenir les choix multiples séparés par des virgules
        return []  


class Invitation(models.Model):
    email = models.EmailField()
    code = models.CharField(max_length=100, unique=True, default=get_random_string)
    invited_by = models.ForeignKey(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    used = models.BooleanField(default=False)
    def __str__(self):
        return self.email


class Notification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    read = models.BooleanField(default=False)