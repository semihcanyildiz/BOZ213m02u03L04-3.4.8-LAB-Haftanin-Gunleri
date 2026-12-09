#boz213m02u03L04 Haftanın Günleri
class WeekDayError(Exception):
    pass


class Weeker:
    __DAYS = ["Pzt", "Sal", "Çrş", "Prş", "Cum", "Cts", "Paz"]

    def __init__(self, day):
        if day not in self.__DAYS:
            raise WeekDayError
        self.__day_index = self.__DAYS.index(day)

    def __str__(self):
        return self.__DAYS[self.__day_index]

    def add_days(self, n):
        self.__day_index = (self.__day_index + n) % 7

    def subtract_days(self, n):
        self.__day_index = (self.__day_index - n) % 7


try:
    weekday = Weeker('Pzt')
    print(weekday)
    weekday.add_days(15)
    print(weekday)
    weekday.subtract_days(23)
    print(weekday)
    weekday = Weeker('Pazartesi')
except WeekDayError:
    print("Üzgünüm ama bu şekilde hizmet edemem.")
