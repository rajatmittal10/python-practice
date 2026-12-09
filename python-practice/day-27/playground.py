# def add(*args):
#     sum=0
#     for n in args:
#         sum+=n
#     return sum
# print(add(3,5,6))
def calculate(n,**kwargs):
    print(kwargs)
    n+=kwargs["add"]
    n*=kwargs["multiplication"]
    print(n)
calculate(2,add=3,multiplication=5)