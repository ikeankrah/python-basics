# This is a basic code for a calculator using a function, for loop and try/except
def calt(a,b, op):
    if op == "+":
        return a+b
    elif op == "-":
        return a-b
    elif op == "*":
        return a*b
    elif op == "/":
        return a/b
    else:
            print("Invalid operation")

# I struggled on the try/except code for the ZeroDivisionError

# I thought that I had to raise the error for elif op == "/" specifically

# Also, I thought that I had to use both raising of the error and
# using of try/except before it worked but that was not the case,
# just using try/except was fine
for a,b in [(2,0), (5,8), (7,9)]:
    try:
        print(calt(a,b, "/"))
    except ZeroDivisionError as e:
        print(f"Error: {e}")