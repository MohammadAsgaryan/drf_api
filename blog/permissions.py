from rest_framework import permissions

class IsOwnerOrReadOnly(permissions.BasePermission):
    def has_object_permission(self, request, view, obj):
        # اجازه فقط برای خواندن اگر متد safe باشه (GET, HEAD, OPTIONS)
        if request.method in permissions.SAFE_METHODS:
            return True

        # فقط سازنده پست اجازه ویرایش یا حذف داره
        return obj.user == request.user
