from django.db import models

class Brend(models.Model):
    brand_name = models.CharField(max_length=250,
                                  )
    
    def __str__(self):
        return self.brand_name
    
class Size(models.Model):
    size = models.CharField(max_length=10,
                            )
    def __str__(self):
        return self.size
    
class Colors(models.Model):
    color = models.CharField(max_length=50, 
                             )
    def __str__(self):
        return self.color

class Clothes(models.Model):
    title = models.CharField(max_length=240)
    brand = models.ForeignKey(Brend,on_delete=models.CASCADE,blank=True,
                              null=True,)
    size = models.ForeignKey(Size,on_delete=models.CASCADE,blank=True,
                              null=True,)
    color = models.ForeignKey(Colors,on_delete=models.CASCADE,blank=True,
null=True,)
    image = models.ImageField(upload_to='product/',
                              blank=True,
                              null=True,)
    price = models.IntegerField()
    descration = models.TextField()
    create_data = models.DateTimeField(
        auto_now_add=True,
    )
    def __str__(self):
        return self.title 

