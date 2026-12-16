
from django.shortcuts import render, redirect
from .models import GymMember
from django.db.models import Q



def home(request):
    search_query = request.GET.get('search', '')

    members = GymMember.objects.all()

    if search_query:
        members = members.filter(
            Q(member_name__icontains=search_query) |
            Q(city__icontains=search_query)
        )

    total_members = GymMember.objects.count()
    paid_members = GymMember.objects.filter(payment_status='Paid').count()
    pending_members = GymMember.objects.filter(payment_status='Pending').count()

    return render(request, 'gym/home.html', {
        'members': members,
        'total_members': total_members,
        'paid_members': paid_members,
        'pending_members': pending_members,
        'search_query': search_query,
    })


def add_member(request):
    if request.method == 'POST':
        GymMember.objects.create(
            member_name=request.POST['member_name'],
            age=request.POST['age'],
            city=request.POST['city'],
            membership_type=request.POST['membership_type'],
            duration=request.POST['duration'],
            contact=request.POST['contact'],
            email=request.POST['email'],
            monthly_fees=request.POST['monthly_fees'],
            payment_status=request.POST['payment_status'],
            joining_date=request.POST['joining_date']
        )
        return redirect('home')

    return render(request, 'gym/add_member.html')



def edit_member(request, id):
    member = GymMember.objects.get(id=id)

    if request.method == 'POST':
        member.member_name = request.POST['member_name']
        member.age = request.POST['age']
        member.city = request.POST['city']
        member.membership_type = request.POST['membership_type']
        member.duration = request.POST['duration']
        member.contact = request.POST['contact']
        member.email = request.POST['email']
        member.monthly_fees = request.POST['monthly_fees']
        member.payment_status = request.POST['payment_status']
        member.joining_date = request.POST['joining_date']

        member.save()

        return redirect('home')

    return render(request, 'gym/edit_member.html', {'member': member})


def delete_member(request, id):
    member = GymMember.objects.get(id=id)
    member.delete()

    return redirect('home')
