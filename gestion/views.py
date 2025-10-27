from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Adherent, Cotisation, TypeCotisation
from .forms import AdherentForm, CotisationForm

@login_required
def tableau_bord(request):
    total_adherents = Adherent.objects.count()
    total_cotisations = Cotisation.objects.count()
    cotisations_payees = Cotisation.objects.filter(statut='paye').count()
    montant_total = sum(cotisation.montant for cotisation in Cotisation.objects.filter(statut='paye'))
    
    # Dernières cotisations
    dernieres_cotisations = Cotisation.objects.all().select_related('adherent')[:5]
    
    return render(request, 'gestion/tableau_bord.html', {
        'total_adherents': total_adherents,
        'total_cotisations': total_cotisations,
        'cotisations_payees': cotisations_payees,
        'montant_total': montant_total,
        'dernieres_cotisations': dernieres_cotisations,
    })

@login_required
def adherent_list(request):
    adherents = Adherent.objects.all()
    return render(request, 'gestion/liste_adherents.html', {'adherents': adherents})

@login_required
def adherent_detail(request, pk):
    adherent = get_object_or_404(Adherent, pk=pk)
    return render(request, 'gestion/detail_adherent.html', {'adherent': adherent})

@login_required
def adherent_create(request):
    if request.method == 'POST':
        form = AdherentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('gestion:adherent_list')
    else:
        form = AdherentForm()
    return render(request, 'gestion/adherent_form.html', {'form': form})

@login_required
def adherent_update(request, pk):
    adherent = get_object_or_404(Adherent, pk=pk)
    if request.method == 'POST':
        form = AdherentForm(request.POST, instance=adherent)
        if form.is_valid():
            form.save()
            return redirect('gestion:adherent_detail', pk=adherent.pk)
    else:
        form = AdherentForm(instance=adherent)
    return render(request, 'gestion/adherent_form.html', {'form': form})

@login_required
def liste_cotisations(request):
    cotisations = Cotisation.objects.all().select_related('adherent', 'type_cotisation')
    statut_filter = request.GET.get('statut', '')
    
    if statut_filter:
        cotisations = cotisations.filter(statut=statut_filter)
    
    return render(request, 'gestion/liste_cotisations.html', {
        'cotisations': cotisations,
        'statut_filter': statut_filter
    })

@login_required
def detail_cotisation(request, pk):
    cotisation = get_object_or_404(Cotisation, pk=pk)
    return render(request, 'gestion/detail_cotisation.html', {'cotisation': cotisation})

@login_required
def ajouter_cotisation(request):
    if request.method == 'POST':
        form = CotisationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('gestion:liste_cotisations')
    else:
        form = CotisationForm()
    
    return render(request, 'gestion/cotisation_form.html', {'form': form})

@login_required
def modifier_cotisation(request, pk):
    cotisation = get_object_or_404(Cotisation, pk=pk)
    if request.method == 'POST':
        form = CotisationForm(request.POST, instance=cotisation)
        if form.is_valid():
            form.save()
            return redirect('gestion:detail_cotisation', pk=cotisation.pk)
    else:
        form = CotisationForm(instance=cotisation)
    
    return render(request, 'gestion/cotisation_form.html', {'form': form})