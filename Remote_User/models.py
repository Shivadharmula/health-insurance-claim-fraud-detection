from django.db import models


class ClientRegister_Model(models.Model):
    username = models.CharField(max_length=30)
    email = models.EmailField(max_length=30)
    password = models.CharField(max_length=10)
    phoneno = models.CharField(max_length=10)
    country = models.CharField(max_length=30)
    state = models.CharField(max_length=30)
    city = models.CharField(max_length=30)
    gender = models.CharField(max_length=30)
    address = models.CharField(max_length=30)


class insurance_claim_frauds(models.Model):

    RID = models.TextField()
    Sum_Insured = models.TextField()
    age = models.TextField()
    sex = models.TextField()
    weight = models.TextField()
    bmi = models.TextField()
    hereditary_diseases = models.TextField()
    no_of_dependents = models.TextField()
    smoker = models.TextField()
    city = models.TextField()
    bloodpressure = models.TextField()
    diabetes = models.TextField()
    regular_ex = models.TextField()
    job_title = models.TextField()
    claim = models.TextField()
    Prediction = models.TextField()


class detection_accuracy(models.Model):

    names = models.CharField(max_length=300)
    ratio = models.CharField(max_length=300)


class detection_ratio(models.Model):

    names = models.CharField(max_length=300)
    ratio = models.CharField(max_length=300)
