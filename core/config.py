# Import the necessary tools to manage and validate environment variables
from pydantic_settings import BaseSettings, SettingsConfigDict

# Create a configuration class to define our application's settings
class Settings(BaseSettings):
    
    # Define a required setting. Pydantic ensures this exists and is a string.
    DATABASE_URL: str
    
    # Tell Pydantic to look for a file named ".env" to read the values from
    model_config = SettingsConfigDict(env_file=".env")

# Create the final settings object. 
# It automatically loads, checks, and stores the values from the .env file.
settings = Settings()