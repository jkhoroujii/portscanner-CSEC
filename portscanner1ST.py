### 1ST TRIAL: UNDERSTANDING BASICS OF PORT SCANNING ONLY ###

import socket
from IPy import *
import threading 

    """
    take target ip, treat it as IP using IPy and if rejected then assume its hostname 
    and use socket library to convert name to ip address,
    pick port range 1-1024 and for each, 
    create tcp socket with timeout (0.5sec), try connecting to target ip on that port (accept or fail message), then close socket
    then output which ports were open 
    """

    def scan_port(ip_addr, port):
        # open socket and check if any ip addresses are connected. If not then return open, otherwise set timeout for checks 
        try:
            trial_socket = socket.socket()
            trial_socket.settimeout(0.5)
            trial_socket.connect((ip_addr, port))
            trial_socket.close()
            return True
        except:
            return False 

    def check_ip(ip_addr):
        # ensure that passed IP exists and is useable, otherwise get the name instead of number 
        try:
            IP(ip_addr)
            return ip_addr
        except:
            return socket.gethostbyname(ip_addr)
        
    def main_scan(ip_addr):
        # recieve target, pass to check ip, then loop through ports (call scan port for each), print
        target_ip = check_ip(ip_addr)
        for this_port in range(1, 1025):
            open_port = scan_port(target_ip, this_port)
            if open_port:
                print(f"Port {this_port} is open")


### TRIAL 2: MULTITHREADING TO INCREASE TIME COMPLEXITY ###

        """
        turn each port to be scanned into a thread
        """
    def check_ip(ip_addr):
        # ensure that passed IP exists and is useable, otherwise get the name instead of number 
        try:
            IP(ip_addr)
            return ip_addr
        except:
            return socket.gethostbyname(ip_addr)


    def scan_port(ip_addr, target_port):
        # copy paste function from original basic scanner 
        try:
            trial_socket = socket.socket()
            trial_socket.settimeout(0.5)
            trial_socket.connect((ip_addr, target_port))
            trial_socket.close()
            return True
        except:
            return False 
        
    
    def multithreaded_scan(ip_addr, target_port): 
        # create list of active threads, create individual threads for each port then append to list 
        threads_list = []
        for _ in range(1025):
            individual_thread = threading.Thread(target=scan_port, args=(ip_addr, target_port))
            threads_list.append(individual_thread)
            individual_thread.start()
        for each_thread in range(len(threads_list)): 
            each_thread.join()