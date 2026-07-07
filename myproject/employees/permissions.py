from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsVisitor(BasePermission):
    def has_permission(self, request, view):
        return request.method in SAFE_METHODS


class IsWatcherOrAdmin(BasePermission):
    message = "У вас нет прав на перемещение сотрудников между столами."

    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and (request.user.is_staff or request.user.is_superuser)
        )


class IsAdmin(BasePermission):
    message = "У вас нет прав на управление сотрудниками."

    def has_permission(self, request, view):
        return bool(
            request.user
            and request.user.is_authenticated
            and request.user.is_superuser
        )