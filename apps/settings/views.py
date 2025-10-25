from django.shortcuts import render
from .models import SiteInfo

def index(request):
    site_info = SiteInfo.objects.first()
    return render(request, 'index.html', {'site_info': site_info})
git config --global user.name