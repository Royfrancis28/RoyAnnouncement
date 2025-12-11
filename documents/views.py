from django.shortcuts import render
from django.contrib.auth.decorators import login_required

# Dummy document requests
dummy_requests = [
    {'doc_type': 'TOR', 'status': 'Pending', 'request_date': '2025-11-30', 'pickup_date': '2025-12-10'},
    {'doc_type': 'Good Moral', 'status': 'Ready', 'request_date': '2025-11-25', 'pickup_date': '2025-12-05'},
]

@login_required
def document_requests_view(request):
    return render(request, 'documents/requests.html', {'requests': dummy_requests, 'form': None})
