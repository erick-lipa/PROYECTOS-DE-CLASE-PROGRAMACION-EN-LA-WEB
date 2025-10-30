from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView, TemplateView
from django.urls import reverse_lazy
from .models import Producto
from .forms import ProductoForm, RegistroForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.shortcuts import redirect
from django.shortcuts import redirect
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages 
from django.contrib.auth.decorators import login_required
from .forms import CompraForm
from django.shortcuts import get_object_or_404
from django.urls import reverse_lazy

class AdminRequiredMixin(LoginRequiredMixin):
    """
    Permite solo al admin realizar la acción.
    Redirige a la página principal si el usuario no es admin.
    Redirige al login si no está autenticado.
    """
    login_url = '/accounts/login/'

    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_superuser:
            # Mostramos un mensaje
            messages.warning(request, "No tienes permisos para acceder a esta página.")
            return redirect('home')  # Redirige a la página principal
        return super().dispatch(request, *args, **kwargs)
    
class HomeView(ListView):
    model = Producto
    template_name = 'home.html'
    context_object_name = 'productos'
    paginate_by = 8

class ProductoDetailView(DetailView):
    model = Producto
    template_name = 'producto_detail.html'
    context_object_name = 'producto'

class ProductoCreateView(AdminRequiredMixin, CreateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'producto_form.html'

class ProductoUpdateView(LoginRequiredMixin, UpdateView):
    model = Producto
    form_class = ProductoForm
    template_name = 'producto_form.html'
    login_url = '/login/'
    success_url = reverse_lazy('home') 

class ProductoDeleteView(AdminRequiredMixin, DeleteView):
    model = Producto
    template_name = 'producto_confirm_delete.html'
    success_url = reverse_lazy('home')


@login_required
def comprar_producto(request, pk):
    producto = get_object_or_404(Producto, pk=pk)
    if request.method == 'POST':
        form = CompraForm(request.POST)
        if form.is_valid():
            compra = form.save(commit=False)
            compra.usuario = request.user
            compra.producto = producto
            compra.save()
            return redirect('home')  # después de comprar, va a home
    else:
        form = CompraForm()
    return render(request, 'compra.html', {'form': form, 'producto': producto})

# Registro de usuario simple
def registro_view(request):
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = RegistroForm()
    return render(request, 'registration/register.html', {'form': form})