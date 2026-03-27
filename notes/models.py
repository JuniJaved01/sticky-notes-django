from django.db import models
from django.contrib.auth.models import User

# 📌 Yeh model ek note ko represent karta hai
class Note(models.Model):
    # har note ek specific user se linked hoga
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    # note ka title
    title = models.CharField(max_length=200)

    # note ka content / description
    content = models.TextField()

    # admin panel ya console me title show karne ke liye
    def __str__(self):
        return self.title