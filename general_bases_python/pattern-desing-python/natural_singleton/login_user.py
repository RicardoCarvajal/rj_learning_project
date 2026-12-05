import SingletonConfig

def init(username):
    SingletonConfig.current_user = username
    SingletonConfig.preferences["dark_mode"] = True
    print(f"Usuario actual {username}")