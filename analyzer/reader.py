
def read_log_lines(log_path): #log path is path of log file 
    with open(log_path,"r") as log_file:
        return [line.strip() for line in log_file if line.strip()]#removed whitespaces and empty lines