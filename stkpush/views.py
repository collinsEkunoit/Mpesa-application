from django.http import HttpResponse
import requests
from requests.auth import HTTPBasicAuth
import json
from .credentials import MpesaAccessToken, LipanaMpesaPpassword

from django.shortcuts import render, redirect
from django.contrib import messages



def home(request):
    return render(request, 'home.html', {'navbar':'home'})


def token(request):
    access_token = MpesaAccessToken.get_access_token()
    if access_token:
        return render(request, 'token.html', {"token": access_token})
    else:
        return render(request, 'token.html', {"error": "Failed to get access token"})



def pay(request):
    if request.method == "POST":
        try:
            phone = request.POST.get('phone', '').strip()
            amount = request.POST.get('amount', '').strip()
            
            # Validation
            if not phone or not amount:
                messages.error(request, "Phone number and amount are required")
                return redirect('stkpush:stk')
            
            if not phone.startswith('254') or len(phone) != 12:
                messages.error(request, "Invalid phone number. Use format 254...")
                return redirect('stkpush:stk')
            
            try:
                amount_value = float(amount)
                if amount_value < 1:
                    messages.error(request, "Amount must be at least 1")
                    return redirect('stkpush:stk')
            except ValueError:
                messages.error(request, "Invalid amount")
                return redirect('stkpush:stk')
            
            access_token = MpesaAccessToken.get_access_token()
            if not access_token:
                messages.error(request, "Failed to get M-Pesa access token. Check credentials.")
                return redirect('stkpush:stk')
            
            # Get fresh password and timestamp
            decode_password, lipa_time = LipanaMpesaPpassword.get_password()
            
            api_url = "https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest"
            headers = {"Authorization": "Bearer %s" % access_token}
            request_data = {
                "BusinessShortCode": LipanaMpesaPpassword.Business_short_code,
                "Password": decode_password,
                "Timestamp": lipa_time,
                "TransactionType": "CustomerPayBillOnline",
                "Amount": int(amount_value),
                "PartyA": phone,
                "PartyB": LipanaMpesaPpassword.Business_short_code,
                "PhoneNumber": phone,
                "CallBackURL": "https://sandbox.safaricom.co.ke/mpesa/",
                "AccountReference": "lydia Asekon",
                "TransactionDesc": "Web Development Charges"
            }

            response = requests.post(api_url, json=request_data, headers=headers)
            if response.status_code == 200:
                messages.success(request, "STK Push sent successfully")
            else:
                messages.error(request, f"STK Push failed: {response.status_code}")
        except Exception as e:
            messages.error(request, f"Error: {str(e)}")
        return redirect('stkpush:stk')
    
    return render(request, 'pay.html', {'navbar': 'stk'})


def stk(request):
    return render(request, 'pay.html', {'navbar':'stk'})