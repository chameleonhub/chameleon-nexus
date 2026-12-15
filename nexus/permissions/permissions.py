from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from rest_framework.permissions import SAFE_METHODS, BasePermission


class IsSuperUser(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        return bool(user and user.is_authenticated and user.is_superuser)


class IsSuperUserOrReadOnly(BasePermission):
    """Any logged-in user can read; only superusers can write."""

    def has_permission(self, request, view):
        user = request.user
        if not (user and user.is_authenticated):
            return False
        return request.method in SAFE_METHODS or user.is_superuser


class SuperUserRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    """Anonymous users go to the login page, other non-superusers get a 403."""

    def test_func(self):
        return self.request.user.is_superuser
