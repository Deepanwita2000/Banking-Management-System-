class Customer:
    def __init__(self,fname , lname , address , gender,email,age):
        self.fname=fname
        self.lname=lname
        self.address=address
        self.gender=gender
        self.email=email
        self.age=age
    
    def __str__(self):
        return self.email
