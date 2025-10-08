from django.http import JsonResponse, HttpResponse
from signalwire.rest import Client

# SignalWire credentials
PROJECT_ID = '86dde4c6-309e-4a39-9e53-678cb0e15a8c'
API_TOKEN = 'PT011b322513e277e68e3db79f9234790ef5dd8db5fd1b0d59'
SPACE_URL = 'tushartech.signalwire.com'

client = Client(PROJECT_ID, API_TOKEN, signalwire_space_url=SPACE_URL)

# Make a call
def make_call(request):
    to_number = '+919350306221'        # Indian test number
    from_number = '+12078498789'       # SignalWire trial number
    call = client.calls.create(
        to=to_number,
        from_=from_number,
        url='https://unminimised-zoraida-unlethargically.ngrok-free.dev/ivr/'  # IVR endpoint
    )
    return JsonResponse({'call_sid': call.sid})

# IVR prompt
def ivr(request):
    response = """
    <Response>
        <Say>Welcome to our service. Press 1 for Sales, 2 for Support.</Say>
        <Gather numDigits="1" action="https://unminimised-zoraida-unlethargically.ngrok-free.dev/ivr/handle/"/>
    </Response>
    """
    return HttpResponse(response, content_type='text/xml')

# Handle IVR input
def ivr_handle(request):
    digit = request.GET.get('Digits')
    if digit == '1':
        message = "Connecting to Sales."
    elif digit == '2':
        message = "Connecting to Support."
    else:
        message = "Invalid choice. Goodbye."
    response = f"<Response><Say>{message}</Say></Response>"
    return HttpResponse(response, content_type='text/xml')
