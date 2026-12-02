class EmployeeSalary:

    hourly_payment = 400
   
    def __init__(self, name, hours=None, rest_days=0, email=None):
        self.name = name
        self.hours = hours
        self.rest_days = rest_days
        self.email = email
       
    @classmethod
    def get_hours(cls, name, hours=None, rest_days=0, email=None):
        if hours is None:
            if rest_days < 0:
                rest_days = 0
            elif rest_days > 7:
                rest_days = 7
            hours = (7 - rest_days) * 8
        return cls(name, hours, rest_days, email)

    @classmethod
    def get_email(cls, name, hours=None, rest_days=0, email=None):
        if email is None:
            email = f"{name}@email.com"
        return cls(name, hours, rest_days, email)

    @classmethod
    def set_hourly_payment(cls, new_hourly_payment):
        cls.hourly_payment = new_hourly_payment

    def salary(self):
        return self.hours * self.hourly_payment