import os
import dotenv


class App_Config:
    def __init__(self):
        dotenv.load_dotenv()
        self.DATABASE_USER = os.getenv('DATABASE_USER')
        self.DATABASE_PASSWORD = os.getenv('DATABASE_PASSWORD')
        self.DATABASE_HOST = os.getenv('DATABASE_HOST', 'localhost')
        self.DATABASE_PORT = os.getenv('DATABASE_PORT', '3306')
        self.DATABASE_NAME = os.getenv('DATABASE_NAME', 'alunos')