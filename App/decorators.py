from django.shortcuts import redirect
from django.contrib import messages

def user_login_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.session.get('user_id'):
            messages.warning(request, "Login required to access this page.")
            return redirect('user_login')
        return view_func(request, *args, **kwargs)
    return wrapper
