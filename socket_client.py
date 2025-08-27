import socket
import json

item_conditions = ["name","age","hand"]
item = {item_conditions[0]: "X" ,item_conditions[1]:"",item_conditions[2]:""}
message = ""
def get_item_details():
    global message
    for i in range(len(item_conditions)):
        print("enter the item's " + item_conditions[i])
        message = input(" -> ")  # take input
        item[item_conditions[i]] = message

    return message

def client_program():
    host = socket.gethostname()  # as both code is running on same pc
    port = 5000  # socket server port number

    client_socket = socket.socket()  # instantiate
    client_socket.connect((host, port))  # connect to the server

    text = get_item_details()
    json_str = json.dumps(item)
    bytes_obj = bytes(json_str, 'utf-8')

    while text.lower().strip() != 'no':
        client_socket.send(bytes_obj)
        data = client_socket.recv(1024).decode()  # receive response

        print('Received from server: ' + data)  # show in terminal
        get_item_details()

    client_socket.close()  # close the connection


if __name__ == '__main__':
    client_program()