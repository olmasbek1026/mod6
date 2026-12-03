from django.contrib import messages

from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import check_password
from django.contrib.auth.models import User
from app.models import Contact
from django.shortcuts import render, redirect


def register_view(request):
    if request.method == "GET":
        return render(request, "register.html")

    username = request.POST.get("username")
    password1 = request.POST.get("password1")
    password2 = request.POST.get("password2")

    query = User.objects.filter(username=username)
    if not username:
        messages.error(request, "Login kiriting")
        return redirect("register")
    elif query.exists():
        messages.error(request, "login yoki paroll xato ")
        return redirect("register")
    elif password1 != password2:
        messages.error(request, "login yoki paroll xato")
        return redirect("register")




    User.objects.create_user(username=username, password=password1)
    return redirect("login")


def login_view(request):
    if request.method == "GET":
        return render(request, "login.html")
    else:
        username = request.POST.get("username")
        password = request.POST.get("password")
        query = User.objects.filter(username=username)
        if query.exists():
            user = query.first()
            if check_password(password, user.password):
                login(request, user)
                return redirect("contacts")
            else:
                messages.error(request, "Login yoki parol noto'g'ri!")
                return redirect("login")
        else:
            messages.error(request, "Login yoki parol noto'g'ri!")
            return redirect("login")







def logout_view(request):
    logout(request)
    return redirect("login")


@login_required(login_url="login")
def contact_list_view(request):
    qidirish = request.GET.get("qidirish")

    contacts = Contact.objects.filter(user=request.user)
    if qidirish:
        contacts = Contact.objects.filter(user=request.user, full_name__icontains=qidirish) | Contact.objects.filter(user=request.user, phone__icontains=qidirish)

    return render(request, "contacts.html", {"contacts": contacts, "qidirish": qidirish, "active": "contacts"})


@login_required(login_url="login")
def contact_add_view(request):
    if request.method == "GET":
        return render(request, "contact_add.html", {"active": "contact_add"})

    full_name = request.POST.get("full_name")
    phone = request.POST.get("phone")
    email = request.POST.get("email")
    address = request.POST.get("address")

    query = Contact.objects.filter(user=request.user, phone=phone)
    if not full_name:
        messages.error(request, "F.I.O kiriting")
        return redirect("contact_add")
    elif not phone:
        messages.error(request, "Telefon  raqam kiriting")
        return redirect("contact_add")
    elif query.exists():
        messages.error(request, "Bu raqam allaqachon mavjud.")
        return redirect("contact_add")

    Contact.objects.create(user=request.user, full_name=full_name, phone=phone, email=email, address=address)
    messages.success(request, "Kontakt muvaffaqiyatli saqlandi!")
    return redirect("contacts")


@login_required(login_url="login")
def contact_edit_view(request, id):
    contact = Contact.objects.filter(id=id, user=request.user).first()
    if not contact:
        messages.error(request, "Kontakt topilmadi")
        return redirect("contacts")

    if request.method == "GET":
        return render(request, "contact_edit.html", {"contact": contact, "active": "contacts"})

    full_name = request.POST.get("full_name")
    phone = request.POST.get("phone")

    query = Contact.objects.filter(user=request.user, phone=phone).exclude(id=id)
    if not full_name:
        messages.error(request, "F.I.O kiriting")
        return redirect("contact_edit", id=id)
    elif not phone:
        messages.error(request, "Telefon kiriting")
        return redirect("contact_edit", id=id)
    elif query.exists():
        messages.error(request, "Bu raqam allaqachon mavjud.")
        return redirect("contact_edit", id=id)

    contact.full_name = full_name
    contact.phone = phone
    contact.email = request.POST.get("email")
    contact.address = request.POST.get("address")
    contact.save()
    messages.success(request, "Kontakt muvaffaqiyatli saqlandi!")
    return redirect("contacts")


@login_required(login_url="login")
def contact_delete_view(request, id):
    if request.method == "GET":
        return redirect("contacts")

    Contact.objects.filter(id=id, user=request.user).delete()
    messages.success(request, "Kontakt o'chirildi!")
    return redirect("contacts")


