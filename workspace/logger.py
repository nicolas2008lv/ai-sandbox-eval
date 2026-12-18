from datetime import datetime


def log_msg(m, lvl="info", out=None):
    # Messy implementation to refactor for readability
    t = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    s = "[" + t + "] " + lvl.upper() + ": " + str(m)
    if out is not None:
        f = open(out, "a")
        f.write(s + "\n")
        f.close()
    else:
        print(s)
    return s


if __name__ == "__main__":
    line = log_msg("started", "info")
    assert "INFO: started" in line
    print("logger.py tests passed")