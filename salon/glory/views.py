from django.shortcuts import render, redirect
from django.views.generic import CreateView, ListView
from .forms import SalonForm
from .models import Create, Accordion, Carousel, Avatar
from django.core.paginator import Paginator
from .models import Create


def home(request):
    people = Create.objects.all().count()
    avatars = Avatar.objects.all()
    tabs = Accordion.objects.all()
    images = Carousel.objects.all()
    context = {'tabs':tabs, 'images':images,'avatars':avatars, 'people':people}
    return render(request, 'salon/glory/home.html', context)


class CreateListView(ListView):
    model = Create
    context_object_name = 'lashes'
    paginate_by = 5
    template_name = 'salon/glory/shape.html'

class CreateCreateView(CreateView):
    template_name = 'salon/glory/my_form.html'
    model = Create
    form_class = SalonForm
    success_url = '/glory/'
