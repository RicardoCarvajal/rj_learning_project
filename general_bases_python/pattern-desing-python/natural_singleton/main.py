import login_user
import wellcome_user

if __name__ == "__main__":

    login_user.init("Ricardo")
    login_user.init("Ricardo Jose")

    print("-"*30)

    wellcome_user.show_wellcome()

