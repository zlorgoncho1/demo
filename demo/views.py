from django.http import HttpResponse
import datetime

def home(request):
    return HttpResponse("Bonjour ISI! On est le {}".format(datetime.datetime.now()))