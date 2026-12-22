def sample(*args):
    print(args)
    print(type(args))

def student_details(**kwargs):
    print(kwargs)
    print(type(kwargs))

sample(10,20,30,40,50,60)

student_details(name="Vignesh", course ="Python")