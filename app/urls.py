from django.urls import path
from app.views import register_view, login_view, logout_view
from app.views import contact_list_view, contact_add_view, contact_edit_view, contact_delete_view

urlpatterns = [
    path("auth/register", register_view, name="register"),
    path("auth/login", login_view, name="login"),
    path("auth/logout", logout_view, name="logout"),
    path("", contact_list_view, name="contacts"),
    path("contacts/add", contact_add_view, name="contact_add"),
    path("contacts/<int:id>/edit", contact_edit_view, name="contact_edit"),
    path("contacts/<int:id>/delete", contact_delete_view, name="contact_delete"),
]
