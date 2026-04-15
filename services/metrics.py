import psutil

def get_metrics():
    """
    This function get the system status  
    """


    cpu_threshold = 0.1
    cpu_percent = psutil.cpu_percent(interval=1)
    memmory_percent = psutil.virtual_memory().percent
    disk_percent = psutil.disk_usage('/').percent
    status = "HIGH CPU" if cpu_percent > cpu_threshold else "Healthy" 

    return{
        "cpu_percent ": cpu_percent,
        "mem_percent ": memmory_percent,
        "disk_percent ": disk_percent,
        "status_code ": status
    } 