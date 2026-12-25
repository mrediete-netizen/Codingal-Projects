x = input("Are you sure you want to shut down your computer?")
def shutdown(x):
    if x == "yes":
        print("Shutting down...")
    elif x == "no":
        print("Abort Shutdown")
    else:
        print("Sorry, I don't understand.")
shutdown(x)