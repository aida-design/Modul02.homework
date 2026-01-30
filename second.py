CONNECTION_STRING = "Server=myServer;Database=myDb;User Id=myUser;Password=myPass;"

class DatabaseService:
    def connect(self):
        print(f"Connecting using {CONNECTION_STRING}")

class LoggingService:
    def log(self, message):
        print(f"Logging '{message}' using {CONNECTION_STRING}")
