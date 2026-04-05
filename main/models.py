from django.db import models

class Messages(models.Model):

    name = models.CharField(max_length=100, blank=False, verbose_name='Customer Name')
    email = models.EmailField(blank=False, verbose_name='Customer Email')
    phone = models.CharField(max_length=15, blank=True, verbose_name='Customer Phone')
    subject = models.CharField(max_length=250, blank=False, verbose_name='Subject')
    message = models.TextField(blank=False, verbose_name='Message')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.subject

class NewsLetters(models.Model):

    email = models.EmailField(blank=False, verbose_name='News Letter Email')
    received_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.email

class Service(models.Model):

    title = models.CharField(max_length=150, blank=False)
    bs_icon = models.CharField(max_length=150, blank=False)
    content = models.TextField(blank=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
    

class Blogs(models.Model):

    title = models.CharField(max_length=150, blank=False)
    image = models.ImageField(upload_to='blog_pictures/', blank=True, null=True)
    content = models.TextField(blank=False)
    created_at = models.DateTimeField(auto_now_add=True)


class Clients(models.Model):

    title = models.CharField(max_length=150, blank=False)
    image = models.ImageField(upload_to='client_logos/', blank=True, null=True)
    url = models.TextField(blank=False)
    created_at = models.DateTimeField(auto_now_add=True)