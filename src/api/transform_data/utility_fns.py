# this file is a work in porgressß
import re

from datetime import datetime

def convert_unix_timestamp_to_timestamp(unix_timestamp):
    if unix_timestamp is None:
        return None
    date = datetime.fromtimestamp(unix_timestamp)
    return date.strftime("%Y-%m-%d %H:%M:%S")


def truncate_string(input_string):
    if input_string is None:
        return None
    if len(input_string) <= 100:
        return input_string
    else:
        return input_string[:97] + "..."
    

def strip_html(text):
    """
    Remove basic HTML tags from job descriptions
    """
    if not text:
        return text
    return re.sub(r"<.*?>", "", text)
