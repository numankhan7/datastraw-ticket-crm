from django.db.models import Q
from django.shortcuts import get_object_or_404, render, redirect
from .forms import LoginForm, NoteForm, RegisterForm, TicketForm, TicketUpdateForm, UserprofileForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Note, Ticket, UserProfile
from .serializers import TicketCreateSerializer, TicketDetailSerializer, TicketListSerializer, TicketUpdateSerializer

# Base Page
@login_required(login_url='login')
def Basepage(request):
    tickets = Ticket.objects.all()
    search_query = request.GET.get('search', '').strip()
    status_filter = request.GET.get('status', '').strip()

    if search_query:
        tickets = tickets.filter(
            Q(ticket_id__icontains=search_query) |
            Q(customer_name__icontains=search_query) |
            Q(customer_email__icontains=search_query) |
            Q(subject__icontains=search_query) |
            Q(description__icontains=search_query)
        )

    if status_filter:
        tickets = tickets.filter(status=status_filter)

    return render(request, 'ticket_list.html', {
        'tickets': tickets,
        'search_query': search_query,
        'status_filter': status_filter,
        'status_choices': Ticket.STATUS_CHOICES,
    })

# Login View
def LoginView(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, "You have Login successfully")
                return redirect('base')
            else:
                messages.error(request, "Username or Password not valid!")
                return render(request, 'login.html', {'form': form})
        return render(request, 'login.html', {'form': form})
    else:
        form = LoginForm()
        return render(request, 'login.html', {'form': form})

# Logout View
def LogoutView(request):
    logout(request)
    messages.success(request, "You have been Logout Successfully")
    return redirect('login')

#RegisterView
def RegisterView(request):
    if request.method == 'POST':
        Register_form=RegisterForm(request.POST)
        UserProfile_form= UserprofileForm (request.POST)

        if Register_form.is_valid() and UserProfile_form.is_valid():
           Registerform= Register_form.save()
           UserProfileForm=UserProfile_form.save(commit=False)
           Address= UserProfile_form.cleaned_data['Address']
           City= UserProfile_form.cleaned_data['City']
           State= UserProfile_form.cleaned_data['State']
           profile=UserProfile(user=Registerform, Address=Address, City=City, State=State)
           profile.save()
           messages.success(request, "You have been Register succesfully!")
           return redirect('login')
        else:
            messages.error(request, "You have not enter correct data! ")
            return redirect('register')
    else:
        Register_form=RegisterForm()
        UserProfile_form=UserprofileForm()
        return render(request,'register.html',{'Register_form':Register_form, 'UserProfile_form':UserProfile_form})


@login_required(login_url='login')
def TicketCreateView(request):
    if request.method == 'POST':
        form = TicketForm(request.POST)
        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.created_by = request.user
            ticket.save()
            messages.success(request, f'Ticket {ticket.ticket_id} created successfully.')
            return redirect('ticket_detail', ticket_id=ticket.ticket_id)
    else:
        form = TicketForm()

    return render(request, 'ticket_form.html', {'form': form})


@login_required(login_url='login')
def TicketDetailView(request, ticket_id):
    ticket = get_object_or_404(Ticket, ticket_id=ticket_id)
    status_form = TicketUpdateForm(instance=ticket)
    note_form = NoteForm()

    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'update_status':
            status_form = TicketUpdateForm(request.POST, instance=ticket)
            if status_form.is_valid():
                status_form.save()
                messages.success(request, 'Ticket status updated.')
                return redirect('ticket_detail', ticket_id=ticket.ticket_id)
        elif action == 'add_note':
            note_form = NoteForm(request.POST)
            if note_form.is_valid():
                note = note_form.save(commit=False)
                note.ticket = ticket
                note.created_by = request.user
                note.save()
                messages.success(request, 'Note added.')
                return redirect('ticket_detail', ticket_id=ticket.ticket_id)

    return render(request, 'ticket_detail.html', {
        'ticket': ticket,
        'status_form': status_form,
        'note_form': note_form,
    })


class TicketListCreateAPIView(APIView):
    def get(self, request):
        tickets = Ticket.objects.all()
        search_query = request.query_params.get('search', '').strip()
        status_filter = request.query_params.get('status', '').strip()

        if search_query:
            tickets = tickets.filter(
                Q(ticket_id__icontains=search_query) |
                Q(customer_name__icontains=search_query) |
                Q(customer_email__icontains=search_query) |
                Q(subject__icontains=search_query) |
                Q(description__icontains=search_query)
            )

        if status_filter:
            tickets = tickets.filter(status=status_filter)

        serializer = TicketListSerializer(tickets, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = TicketCreateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        ticket = serializer.save(created_by=request.user if request.user.is_authenticated else None)
        return Response(
            {'ticket_id': ticket.ticket_id, 'created_at': ticket.created_at},
            status=status.HTTP_201_CREATED
        )


class TicketDetailAPIView(APIView):
    def get_object(self, ticket_id):
        return get_object_or_404(Ticket, ticket_id=ticket_id)

    def get(self, request, ticket_id):
        ticket = self.get_object(ticket_id)
        serializer = TicketDetailSerializer(ticket)
        return Response(serializer.data)

    def put(self, request, ticket_id):
        ticket = self.get_object(ticket_id)
        serializer = TicketUpdateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        new_status = serializer.validated_data.get('status')
        note_text = serializer.validated_data.get('notes')

        if new_status:
            ticket.status = new_status
            ticket.save(update_fields=['status', 'updated_at'])

        if note_text:
            Note.objects.create(
                ticket=ticket,
                note_text=note_text,
                created_by=request.user if request.user.is_authenticated else None
            )

        ticket.refresh_from_db()
        return Response({'success': True, 'updated_at': ticket.updated_at})
