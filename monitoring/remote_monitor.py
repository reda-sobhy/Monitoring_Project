"""
Remote System Monitoring Functions
"""

from fabric import Connection
from database.db_manager import store_in_db

def get_remote_info(host, user, password):
    """
    Get remote system information via SSH
    """
    try:
        conn = Connection(host=host, user=user, connect_kwargs={"password": password})
        cpu = conn.run("lscpu", hide=True).stdout.strip()
        mem = conn.run("free -h", hide=True).stdout.strip()
        os_info = conn.run("uname -a", hide=True).stdout.strip()
        
        result = {"CPU": cpu, "Memory": mem, "OS": os_info}
        store_in_db("Remote", result)
        return result
        
    except Exception as e:
        return {"Error": str(e)}