from django.shortcuts import render, redirect, get_object_or_404
from .forms import CreateHoppForm, UserRegisterForm
from .models import Hopp
from django.http import HttpResponse
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from .forms import InvitationForm
from .models import Invitation
from django.core.mail import send_mail
from django.utils.crypto import get_random_string
from django.contrib.auth.decorators import user_passes_test
from django.contrib import messages

def admin_required(view_func):
    decorated_view_func = login_required(user_passes_test(lambda u: u.is_superuser)(view_func))
    return decorated_view_func

@login_required  # Décorateur pour restreindre l'accès aux utilisateurs connectés
def home(request):
    hopps = Hopp.objects.all()
    context = {'hopps': hopps}
    return render(request, 'hopp/home.html', context)

@login_required
def create(request):
    if not request.user.is_superuser:
        messages.error(request, "Vous n'avez pas la permission de créer des sondages.")
        form = None
    else:
        if request.method == 'POST':
            form = CreateHoppForm(request.POST)
            if form.is_valid():
                hopp = form.save(commit=False)
                hopp.created_by = request.user
                hopp.save()
                return redirect('home')
        else:
            form = CreateHoppForm()
    
    return render(request, 'hopp/create.html', {'form': form})

@login_required
def my_hopps(request):
    user_hopps = Hopp.objects.filter(created_by=request.user)
    context = {'user_hopps': user_hopps}
    return render(request, 'hopp/my_hopps.html', context)

@login_required
def edit_hopp(request, hopp_id):
    hopp = get_object_or_404(Hopp, pk=hopp_id, created_by=request.user)
    if request.method == 'POST':
        form = CreateHoppForm(request.POST, instance=hopp)
        if form.is_valid():
            form.save()
            return redirect('my_hopps')
    else:
        form = CreateHoppForm(instance=hopp)
    context = {'form': form}
    return render(request, 'hopp/edit_hopp.html', context)

@login_required
def vote(request, hopp_id):
    hopp = get_object_or_404(Hopp, pk=hopp_id)

    if request.method == 'POST':
        selected_option = request.POST.get('hopp')
        multiple_choices = request.POST.getlist('multiple_choice')
        short_answer = request.POST.get('short_answer')

        if selected_option:
            if selected_option == 'option1':
                hopp.option_one_count += 1
            elif selected_option == 'option2':
                hopp.option_two_count += 1
            elif selected_option == 'option3':
                hopp.option_three_count += 1
            else:
                return HttpResponse(400, 'Invalid form option')
        
        if multiple_choices and hopp.question_type == 'multiple_choice':
            for option in multiple_choices:
                if option == 'option1':
                    hopp.option_one_count += 1
                elif option == 'option2':
                    hopp.option_two_count += 1
                elif option == 'option3':
                    hopp.option_three_count += 1
                else:
                    return HttpResponse(400, 'Invalid form option')
        
        if short_answer:
            hopp.short_answer = short_answer

        hopp.save()
        return redirect('results', hopp_id=hopp_id)
    
    context = {'hopp': hopp}
    return render(request, 'hopp/vote.html', context)

@login_required  # Décorateur pour restreindre l'accès aux utilisateurs connectés
def results(request, hopp_id):
    hopp = get_object_or_404(Hopp, pk=hopp_id)
    context = {'hopp': hopp}
    return render(request, 'hopp/results.html', context)

# formulaire d'inscription 
def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserRegisterForm()
    return render(request, 'hopp/register.html', {'form': form})

# Suppression du sondage
@login_required
def delete_hopp(request, hopp_id):
    hopp = get_object_or_404(Hopp, pk=hopp_id, created_by=request.user)
    hopp.delete()
    return redirect('home')

# les sondages créés par l'utilisateur
@login_required
def my_hopps(request):
    user_hopps = Hopp.objects.filter(created_by=request.user)
    context = {'user_hopps': user_hopps}
    return render(request, 'hopp/my_hopps.html', context)

@login_required
def send_invitation(request):
    if request.method == 'POST':
        form = InvitationForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            code = get_random_string(32)
            invitation = Invitation.objects.create(
                email=email,
                code=code,
                invited_by=request.user
            )
            # Envoi de l'invitation par e-mail ici
            send_mail(
                'Vous êtes invité !',
                f'Utilisez ce lien pour vous inscrire : http://votre-domaine.com/invitations/accept/{code}/',
                'from@example.com',
                [email],
                fail_silently=False,
            )
            return redirect('my_hopps')
    else:
        form = InvitationForm()
    return render(request, 'hopp/send_invitation.html', {'form': form})
