from rest_framework import permissions


class IsAdminOrReadOnly(permissions.BasePermission):

    def has_permission(self, request, view):

        # Check whether user is authenticated
        if not bool(request.user and request.user.is_authenticated):
            return False

        # Staff/Admin can access all methods
        if request.user.is_staff:
            return True

        # Normal authenticated users can only read data
        return request.method in permissions.SAFE_METHODS


class IsAdminOrRetrieveOnly(permissions.BasePermission):

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        # Staff users have full access
        if request.user.is_staff:
            return True

        # Normal users can only retrieve individual objects
        return view.action == 'list'


class IsStaffForPatch(permissions.BasePermission):

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        if request.method == 'PATCH':
            return request.user.is_staff

        return True
