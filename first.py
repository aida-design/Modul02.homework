def log(message, level):
    print(f"{level}: {message}")

log("File not found", "ERROR")
log("Low memory", "WARNING")
log("Program started", "INFO")