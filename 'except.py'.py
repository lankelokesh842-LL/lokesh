class shortInputException(Exception):
    def __init__(selferr):
        self.err=err
st=input("enter a string:")
try:
    if len(st)<=3:
        raise shortInputException("string is too short:")
    else:
        print("the text is:",st)
except shortInputexception as e:
    print("error....")
else:
    print("it is else block:")
finally:
    print("it is a finally block:")
