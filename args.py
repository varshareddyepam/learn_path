def employee_details(*args,**kwargs):
    for arg in args:
      print(arg)
    for key, value in kwargs.items():
        print(key, ":", value)


employee_details(1,
    name="Varsha",
    age=22,
    department="IT",
    salary=50000
)