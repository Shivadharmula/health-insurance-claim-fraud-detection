from django.contrib import admin
from django.urls import path, re_path
from django.conf import settings
from django.conf.urls.static import static
from Remote_User import views as remoteuser
from Service_Provider import views as serviceprovider

urlpatterns = [
    path('admin/', admin.site.urls),

    # Remote_User URLs
    path('', remoteuser.index, name="index"),
    path('login/', remoteuser.login, name="login"),
    path('Register1/', remoteuser.Register1, name="Register1"),
    path('Predict_Health_Insurance_Claim_Fraud/', remoteuser.Predict_Health_Insurance_Claim_Fraud, name="Predict_Health_Insurance_Claim_Fraud"),
    path('ViewYourProfile/', remoteuser.ViewYourProfile, name="ViewYourProfile"),

    # Service_Provider URLs
    path('serviceproviderlogin/', serviceprovider.serviceproviderlogin, name="serviceproviderlogin"),
    path('View_Remote_Users/', serviceprovider.View_Remote_Users, name="View_Remote_Users"),
    path('View_Predicted_Health_Insurance_Claim_Fraud_Type_Ratio/', serviceprovider.View_Predicted_Health_Insurance_Claim_Fraud_Type_Ratio, name="View_Predicted_Health_Insurance_Claim_Fraud_Type_Ratio"),
    path('train_model/', serviceprovider.train_model, name="train_model"),
    path('View_Predicted_Health_Insurance_Claim_Fraud_Type/', serviceprovider.View_Predicted_Health_Insurance_Claim_Fraud_Type, name="View_Predicted_Health_Insurance_Claim_Fraud_Type"),
    path('Download_Predicted_DataSets/', serviceprovider.Download_Predicted_DataSets, name="Download_Predicted_DataSets"),

    # Charts using regex
    re_path(r'^charts/(?P<chart_type>\w+)$', serviceprovider.charts, name="charts"),
    re_path(r'^charts1/(?P<chart_type>\w+)$', serviceprovider.charts1, name="charts1"),
    re_path(r'^likeschart/(?P<like_chart>\w+)$', serviceprovider.likeschart, name="likeschart"),
]

# Serve media files during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
