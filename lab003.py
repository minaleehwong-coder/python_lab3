#import sys
#sys.path.append('/path/to/directory/containing/lab_chat')  # Adjust path
import lab_chat as lc

def get_username():
    username = input("Username: ")
    stripped_username = username.strip()
    return stripped_username.upper()

def get_group():
    group = input("Enter the group name you'd like to join: ")
    stripped_group = group.strip()
    return stripped_group.upper()

def get_message():
    message = input("Enter the message you'd like to send: ")
    return message.strip()

def initialize_chat():
    username = get_username()
    group = get_group()
    node = lc.get_peer_node(username)  # Connect as a peer node
    lc.join_group(node, group)  # Join the group
    channel = lc.get_channel(node, group)  # Get the chat channel
    return channel

def start_chat():
    channel = initialize_chat()

    while True:
        try:
            msg = get_message()
            channel.send(msg.encode('utf-8'))
        except (KeyboardInterrupt, SystemExit):
            break
    channel.send("$$STOP".encode('utf-8'))
    print("FINISHED")

#testing functions
username=get_username()
group=get_group()
message=get_message()
print(username, group, message)

#test initialize chat
channel = initialize_chat()
print(type(channel))

#start chat
start_chat()