from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Service, Messages, NewsLetters


# Create your views here.
def homepage(request):
    print('execting homepage')
    print(request.method)

    if request.method == 'POST':

        print('post method')

        action = request.POST.get('form_action')

        if action == 'messages':
            
            msg_name = request.POST.get('name')
            msg_email = request.POST.get('email')
            msg_phone = request.POST.get('phone')
            msg_subject = request.POST.get('subject')
            msg_message = request.POST.get('message')

            print('posting form')
            # Create and save the object in one go
            Messages.objects.create(
                name = msg_name,
                email = msg_email,
                phone = msg_phone,
                subject = msg_subject,
                message = msg_message
            )
            messages.success(request, "Your Message is successfully sent to our Team. We will contact you shortly!")
            print('Your Message is successfully sent to our Team. We will contact you shortly!')
            return redirect('main:homepage')
        
        if action == 'news_letter':

            news_email = request.POST.get('EMAIL')

            NewsLetters.objects.create(
                email = news_email
            )
            messages.success(request, "Successfully registered to Newsletter!")
            print('Successfully registered to Newsletter!')
            return redirect('main:homepage')

    
    services = Service.objects.all().order_by('created_at')

    return render(request, 'main/index.html', context={'services':services})
