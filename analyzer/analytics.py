from collections import Counter
def count_errors_by_hour(parsed_logs):
    """
    Takes a list of parsed log dictionaries.
    Returns a Counter of ERRORs per hour.
    """
    error_lst=[]
    for tmp_dict in parsed_logs:
        if tmp_dict["level"]=="ERROR":
            str_hour=tmp_dict["time"][0:2]
            error_lst.append(str_hour)
    '''counter_list=Counter(error_lst)
    error_dict={}
    for error_hour,count in counter_list.most_common():
        error_dict[error_hour]= count'''
    return Counter(error_lst)
        
