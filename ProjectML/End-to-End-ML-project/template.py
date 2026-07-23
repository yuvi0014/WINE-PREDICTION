import os               # OS operating system functions ke liye (like folders banana)
from pathlib import Path # Paths ko standard format me convert karne ke liye (Windows/Mac/Linux compatibility)
import logging          # Program ke steps ko dynamically log/track karne ke liye

# Logging setup: Isse output me Time, Message Type (INFO), aur actual text print hoga
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

# Project ka naam jise hum 'src' folder ke andar main module banayenge
project_name="mlProject"

# Un sabhi files aur folders ki list jo hume pure project me chahiye
list_of_files = [
    f"src/{project_name}/__init__.py",            # Package initialization file
    f"src/{project_name}/components/__init__.py", # Components package folder (Data ingestion, training, etc.)
    f"src/{project_name}/utils/__init__.py",      # Utils package folder
    f"src/{project_name}/utils/common.py",        # Shared/Common utility helper functions
    f"src/{project_name}/config/__init__.py",     # Configuration package folder
    f"src/{project_name}/config/configuration.py", # Project configurations manage karne ke liye code
    f"src/{project_name}/pipeline/__init__.py",   # Training/Prediction pipelines package folder
    f"src/{project_name}/entity/__init__.py",     # Custom return types/entities folder
    f"src/{project_name}/entity/config_entity.py",# Configurations ke variables ko define karne ke liye
    f"src/{project_name}/constants/__init__.py",  # Constant variables (like file paths) store karne ke liye
    "config/config.yaml",                         # YAML file configurations ke parameters ke liye
    "params.yaml",                                # Model parameters (jaise learning rate, epochs) store karne ke liye
    "schema.yaml",                                # Data columns aur data types ka schema validation ke liye
    "main.py",                                    # Main execution script jo pipeline run karegi
    "app.py",                                     # Web API application (Flask/FastAPI/Streamlit)
    "requirements.txt",                           # Project dependencies/libraries ki list
    "setup.py",                                   # Project ko local package ki tarah install karne ke liye
    "research/trials.ipynb",                      # Jupyter notebook experiments/testing ke liye
    "templates/index.html",                       # Frontend UI ka basic HTML file
]

# List me se ek-ek karke har file ke path par loop chalega
for filepath in list_of_files:
    # Path function se string path ko OS-compatible (Windows me '\' aur Linux me '/') path me badla jata hai
    filepath = Path(filepath)
    
    # Path ko do hisson me toda jata hai: Folder ka rasta (filedir) aur File ka naam (filename)
    filedir, filename = os.path.split(filepath)

    # Agar filedir khali nahi hai (yaani file kisi folder ke andar hai)
    if filedir != "":
        # os.makedirs folder banayega. 'exist_ok=True' ka matlab hai folder pehle se hai toh error mat do
        os.makedirs(filedir, exist_ok=True)
        # Log print karega ki folder banaya ja raha hai
        logging.info(f"Creating directory; {filedir} for the file: {filename}")

    # Agar file pehle se system me nahi hai, YA file pehle se hai par uski size 0 byte (empty) hai
    if (not os.path.exists(filepath)) or (os.path.getsize(filepath) == 0):
        # File ko write mode ("w") me open karte hi ek nayi empty file generate ho jati hai
        with open(filepath, "w") as f:
            pass # pass ka matlab is file ke andar abhi hum kuch likh nahi rahe hain, sirf file bana kar chhod rahe hain
            # Log print karega ki empty file successfully ban gayi hai
            logging.info(f"Creating empty file: {filepath}")

    # Agar file pehle se bani hui hai aur usme data hai, toh use overwrite nahi karenge
    else:
        # Log print karega ki file pehle se exist karti hai (aapka code surakshit hai!)
        logging.info(f"{filename} is already exists")