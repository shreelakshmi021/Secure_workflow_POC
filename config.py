import os

class Config:
    SQLALCHEMY_DATABASE_URI = "sqlite:///secure.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = "super-secret-key"
