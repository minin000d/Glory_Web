import os.path
from django.db import models
from django.urls import reverse
from django.conf import settings

# Создаем модели для записи клиентов на процедуры
# Создаем модель для названия дней в недели.
class Data(models.Model):
    data = models.CharField(max_length=20,
                            help_text="Дни неделя",
                            verbose_name="Выберите день недели")

    def __str__(self):
        return self.data

# Создаем модель для чисел в месяце.
class Number(models.Model):
    number = models.CharField(max_length=5,
                              help_text="Числа месяца",
                               verbose_name="Выберите нужное число")


    def __str__(self):
        return self.number


# Создаем модель для времени ззаписи на процедуры
class Time(models.Model):
    time = models.CharField(max_length=5,
                            help_text="Время работы")


    def __str__(self):
        return self.time



# Создаем модель с названием процедур
class Procedure(models.Model):
    procedure = models.CharField(max_length=100,
                                 help_text="Процедуры")

    def __str__(self):
        return self.procedure

class Month(models.Model):
    month = models.CharField(max_length=50,help_text='Месяц')


    def __str__(self):
        return self.month


# Создаем модель для записи клиентов на процедуры.
class Create(models.Model):
    first_name = models.CharField(max_length=50,
                                  verbose_name="Введите ваше имя")
    last_name = models.CharField(max_length=100,
                                 verbose_name="Введите вашу фамилию")
    month = models.ForeignKey(Month,
                              on_delete=models.CASCADE,
                              verbose_name="Выберите нужный месяц")
    data = models.ForeignKey(Data,
                             on_delete=models.CASCADE,
                             verbose_name="Выберите день недели")
    number = models.ForeignKey(Number,
                               on_delete=models.CASCADE,
                               verbose_name="Выберите число")
    time = models.ForeignKey(Time,
                             on_delete=models.CASCADE,
                             verbose_name="Выберите время на процедуры")
    procedure = models.ForeignKey(Procedure,
                                  on_delete=models.CASCADE,
                              verbose_name="Выберите процедуру")
    phone = models.IntegerField(
                                verbose_name="Введите ваш номер телефона")
    created = models.DateTimeField(auto_now_add=True)



    class Meta:
        indexes = [
            models.Index(fields=['-created'])
        ]
        ordering = ['-created']

    def __str__(self):
        return '%s %s %s' %(self.first_name, self.data, self.number)

    def get_absolute_url(self,):
        return reverse('glory-list', args=[str(self.id)])


# Создаем Аккордеон с ценами на процедуры
class Accordion(models.Model):
    title = models.CharField(max_length=200,
                             null=True, blank=True,
                             verbose_name="Стоимость процедур")
    text = models.CharField(max_length=200,
                            null=True, blank=True,
                            verbose_name="")

    objects = models.Manager()

    def __str__(self):
        return self.title


# Создаем модель карусель
def rename_image(instance, filename):
    upload_to = 'image_carousel'
    ext = filename.split('.')[-1]
    if n_rec == 0:
        max_rec = 0
    else:
        max_rec = Carousel.objects.all().last().id

    max_id = max_rec + 1 # id следующая запись
    photo = 'img_' + str(max_id)
    if instance.pk: # Текущий ID
        filename = '{}{}.{}'.format('img_', instance.pk, ext)
    elif photo: # Имя - файла - текущий ID + 1
        filename = '{}.{}'.format(photo, ext)
    #else:# Случайное имя файла
        filename = '{}{}.{}'.format('img_', uuid4().hex, ext)
    # Возвращаем полный путь к файлу
    return os.path.join(upload_to, filename)

class Carousel(models.Model):
    title_1 = models.CharField(max_length=200,
                               null=True,
                               verbose_name="")
    image = models.ImageField(upload_to='rename_image',
                              null=True, blank=True,
                              verbose_name="")

    objects = models.Manager

    def __str__(self):
        return self.title_1


class Avatar(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL,
                                on_delete=models.CASCADE)
    avatar = models.ImageField(upload_to='images',
                               null=True, blank=True)

    objects = models.Manager

    def __st__(self):
        return self.avatar