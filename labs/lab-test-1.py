#created by willieam
def ATM_login(PIN):
    attempts  = 3 # total attempts
    for i in range(attempts):
        if PIN == 1234:
            print ("Access granted")
            break
        else:
            print ("Wrong PIN")
    print("Account Locked")

login = ATM_login(1234)