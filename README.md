# SMTP
# SMTP Client Using Python Sockets

This project is a simple SMTP client built in Python using raw TCP sockets. The goal of the project was to understand how email communication works at the network level by manually communicating with an SMTP mail server instead of using Python's built-in email libraries.

## About the Project

The program establishes a TCP connection with an SMTP mail server and manually sends the commands required to transmit an email.

Through this project, I gained hands-on experience with socket programming, TCP connections, and the SMTP protocol.

## How It Works

The program follows the SMTP communication process:

1. Creates a TCP socket connection to the mail server.
2. Sends the `HELO` command to begin communication with the server.
3. Sends `MAIL FROM` to specify the sender.
4. Sends `RCPT TO` to specify the recipient.
5. Sends the `DATA` command to begin the email message.
6. Sends the email headers and message body.
7. Sends `.` to indicate the end of the message.
8. Sends `QUIT` to close the SMTP session.
9. Closes the TCP socket connection.

## Technologies Used

- Python
- TCP/IP
- Socket Programming
- SMTP
- DNS / MX Records

## Key Concepts

This project helped me practice and better understand:

- Creating TCP connections using Python sockets
- Communicating directly with network servers
- SMTP commands and server responses
- Email transmission at the application layer
- DNS MX records and mail servers
- Encoding and sending data through sockets

## Project Structure

```text
SMTP/
├── smtp_client.py
└── README.md
```

## Running the Program

Run the Python file from the terminal:

```bash
python3 smtp_client.py
```

The program connects to the configured SMTP server and prints the server's responses to each SMTP command.

## Note

This project was created for educational purposes to explore networking concepts and understand how SMTP communication works using raw sockets.
