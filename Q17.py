class UserAuth:
    def __init__(self, otp):
        self.__otp = otp

    def verify_otp(self, input_otp):
        if input_otp == self.__otp:
            print("Access Granted")
        else:
            print("Access Denied")


auth = UserAuth(1234)

auth.verify_otp(9999)
auth.verify_otp(1234)