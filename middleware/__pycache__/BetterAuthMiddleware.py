# middleware.py
from django.http import JsonResponse
from django.utils.deprecation import MiddlewareMixin
import re

class BetterAuthMiddleware(MiddlewareMixin):
    def __init__(self, get_response):
        self.get_response = get_response
        self.auth_pattern = re.compile(r'^/api/auth/')
        # Initialize your Better Auth instance here
        # from your_auth_module import auth
        # self.auth = auth
        
    def process_request(self, request):
        # Handle /api/auth/* routes
        if self.auth_pattern.match(request.path):
            if request.method in ['POST', 'GET']:
                # Call Better Auth handler
                # return self.auth.handler(request)
                pass
            else:
                return JsonResponse(
                    {'error': 'Method not allowed'}, 
                    status=405
                )
        
        return None

    def process_view(self, request, view_func, view_args, view_kwargs):
        # Add session to request if needed
        if hasattr(view_func, 'requires_auth'):
            session = self.get_session(request)
            if not session:
                return JsonResponse(
                    {'error': 'Unauthorized'}, 
                    status=401
                )
            request.user_session = session['user']
            request.session_data = session['session']
        
        return None
    
    def get_session(self, request):
        # Get session from Better Auth
        # headers = dict(request.headers)
        # return auth.api.get_session(headers=headers)
        pass
