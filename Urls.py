from django.urls import path
from .views import AccountListCreateView, AccountDetailView

urlpatterns = [
    path("", AccountListCreateView.as_view(), name="account-list-create"),  # CREATE + READ(list)
    path("<int:pk>/", AccountDetailView.as_view(), name="account-detail"),  # READ(detail) + UPDATE + DELETE
]
