# views.py
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
import numpy as np
import pickle
import os
from django.conf import settings
from users.app.feature import FeatureExtraction

def UserHome(request):
    return render(request, 'users/userhome.html')

#==================================================================

def ModelMetrics(request):
    return render(request, 'users/metrics.html')

#==================================================================

def Model_Training(request):
    '''
        if you are here looking for the ML code,
        please go and check the 
        1.Phishing URL Detection.ipynb file.
        2. inside users/app/main_code.py.
    '''
    return render(request, 'users/Model_Training.html')


#=====================================================================================================

# Load the model
model_path = os.path.join(settings.MEDIA_ROOT,'model.pkl')
with open(model_path, "rb") as file:
    gbc = pickle.load(file)

@csrf_exempt
def index(request):
    if request.method == "POST":
        url = request.POST.get("url")
        obj = FeatureExtraction(url)
        x = np.array(obj.getFeaturesList()).reshape(1, 30)

        y_pred = gbc.predict(x)[0]
        y_pro_phishing = gbc.predict_proba(x)[0, 0]
        y_pro_non_phishing = gbc.predict_proba(x)[0, 1]

        pred = "It is {0:.2f} % safe to go ".format(y_pro_phishing * 100)
        context = {
            'xx': round(y_pro_non_phishing, 2),
            'url': url,
        }
        return render(request, 'users/urlcheck.html', context)
    
    return render(request, 'users/urlcheck.html', {'xx': -1})

#=====================================================================================================

 
