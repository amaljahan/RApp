from django.db import models
class login_table(models.Model):
    username=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    type=models.CharField(max_length=200)



class pwd_officer_table(models.Model):
    LOGIN=models.ForeignKey(login_table,on_delete=models.CASCADE)
    officer_name=models.CharField(max_length=200)
    place=models.CharField(max_length=200)
    post=models.CharField(max_length=200)
    pin=models.BigIntegerField()
    details=models.CharField(max_length=200)
    contact_number=models.BigIntegerField()
    email=models.CharField(max_length=200)
    photo=models.FileField()


class notification_table(models.Model):
    notification=models.CharField(max_length=200)
    date=models.DateField(max_length=200)


class user_table(models.Model):
    LOGIN = models.ForeignKey(login_table, on_delete=models.CASCADE)
    first_name=models.CharField(max_length=200)
    last_name=models.CharField(max_length=200)
    dob=models.DateField()
    photo=models.FileField()
    gender=models.CharField(max_length=200)
    address=models.CharField(max_length=200)
    place=models.CharField(max_length=200)
    post=models.CharField(max_length=200)
    pin=models.BigIntegerField()
    phone=models.BigIntegerField()
    email=models.CharField(max_length=200)


class complaints_table(models.Model):
    complaints=models.CharField(max_length=200)
    replay=models.CharField(max_length=200)
    time=models.TimeField()
    date=models.DateField()
    photo=models.FileField()
    USER=models.ForeignKey(user_table,on_delete=models.CASCADE)
    lat=models.FloatField(max_length=200)
    long=models.FloatField(max_length=200)


class rating_table(models.Model):
    USER=models.ForeignKey(user_table,on_delete=models.CASCADE)
    rating=models.FloatField()
    date=models.DateField()
    review=models.CharField(max_length=200)


class support_complains_table(models.Model):
    COMPLAINTS=models.ForeignKey(complaints_table,on_delete=models.CASCADE)
    cmnts=models.CharField(max_length=200)
    date=models.DateField()
    USER=models.ForeignKey(user_table,on_delete=models.CASCADE)


class alert_table(models.Model):
    alert=models.CharField(max_length=200)
    date=models.DateField()
    time=models.TimeField()


class assign_pwd_table(models.Model):
    PWD_OFFICERS=models.ForeignKey(pwd_officer_table,on_delete=models.CASCADE)
    COMPLAINTS=models.ForeignKey(complaints_table,on_delete=models.CASCADE)
    date=models.DateField()
    status=models.CharField(max_length=200)


class companies_table(models.Model):
    company_name=models.CharField(max_length=200)
    place=models.CharField(max_length=200)
    post=models.CharField(max_length=200)
    pin=models.BigIntegerField()
    detail=models.CharField(max_length=200)
    contact_number=models.BigIntegerField()
    email=models.CharField(max_length=200)
    proof=models.FileField()
    image=models.FileField()
    LOGIN=models.ForeignKey(login_table,on_delete=models.CASCADE)


class broadcast_table(models.Model):
    ASSIGN_PWD=models.ForeignKey(assign_pwd_table,on_delete=models.CASCADE)
    date=models.DateField()


class requst_table(models.Model):
    BRODCAST=models.ForeignKey(broadcast_table,on_delete=models.CASCADE)
    COMPANIES=models.ForeignKey(companies_table,on_delete=models.CASCADE)
    request=models.CharField(max_length=200)
    status=models.CharField(max_length=200)
    date=models.DateField()


class report_company_table(models.Model):
    REQUEST=models.ForeignKey(requst_table,on_delete=models.CASCADE)
    status=models.CharField(max_length=200)
    photo=models.FileField()
    date=models.DateField()
    report=models.FileField()


class report_pwd_table(models.Model):
    REPORT_COMPANY=models.ForeignKey(report_company_table,on_delete=models.CASCADE)
    status=models.CharField(max_length=200)
    date=models.DateField()
    PWD_OFFICERS=models.ForeignKey(pwd_officer_table,on_delete=models.CASCADE)



class assign_companies_table(models.Model):
    REQUEST=models.ForeignKey(requst_table,on_delete=models.CASCADE)
    status=models.CharField(max_length=200)
    date=models.DateField()









