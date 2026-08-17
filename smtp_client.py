from socket import *
import base64

# Choose a mail server (e.g. NYU mail server) and call it mailserver
# Code Start (enter your dig command as a comment here)
# dig +short MX nyu.edu
# Code End
mailserver = "mxa-00256a01.gslb.pphosted.com"   # Code Start
# Code End
serverPort = 25

# Create socket and establish TCP connection with mailserver
# Code Start
clientSocket = socket(AF_INET, SOCK_STREAM)
clientSocket.connect((mailserver, serverPort))
# Code End
tcp_resp = clientSocket.recv(1024).decode()
print(tcp_resp)

# Send HELO command to begin SMTP handshake.
heloCommand = 'HELO Alice\r\n'
clientSocket.send(heloCommand.encode())
helo_resp = clientSocket.recv(1024).decode()
print(helo_resp)

# Send MAIL FROM command and print response.
# Code Start
mailFrom = "MAIL FROM:<ng3490@nyu.edu>\r\n"
clientSocket.send(mailFrom.encode())
recv2 = clientSocket.recv(1024).decode()
print(recv2)
# Code End

# Send RCPT TO command and print server response.
# Code Start
rcptTo = "RCPT TO:<ng3490@nyu.edu>\r\n"
clientSocket.send(rcptTo.encode())
recv3 = clientSocket.recv(1024).decode()
print(recv3)
# Code End

# Send DATA command and print server response.
# Code Start
dataCmd = "DATA\r\n"
clientSocket.send(dataCmd.encode())
recv4 = clientSocket.recv(1024).decode()
print(recv4)
# Code End

# Send email data.
# Code Start
msg = (
    "From: Natasha Guallpa <ng3490@nyu.edu>\r\n"
    "To: Natasha Guallpa <ng3490@nyu.edu>\r\n"
    "Subject: SMTP Socket Programming Test\r\n"
    "\r\n"
    "Hello Professor,\r\n"
    "This email was sent using raw sockets for Assignment 1.\r\n"
    "Best,\r\n"
    "Natasha\r\n"
)
clientSocket.send(msg.encode())
# Code End

# Send message to close email message.
# Code Start
endmsg = ".\r\n"
clientSocket.send(endmsg.encode())
recv5 = clientSocket.recv(1024).decode()
print(recv5)
# Code End

# Send QUIT command and get server response.
# Code Start
quitCmd = "QUIT\r\n"
clientSocket.send(quitCmd.encode())
recv6 = clientSocket.recv(1024).decode()
print(recv6)
# Code End

clientSocket.close()
