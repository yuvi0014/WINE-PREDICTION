# setuptools library ko import kiya jo package banane aur deploy karne me help karti hai
import setuptools

# README.md file ko read mode ("r") me open kiya taaki iska content website ya package metadata me show kiya ja sake
with open("README.md", "r", encoding="utf-8") as f:
    # README ka poora text read karke long_description variable me store kar liya
    long_description = f.read()


# Aapke package ka initial version. Jab bhi aap major changes karoge, isko '0.0.1' ya '1.0.0' kar sakte ho
__version__ = "0.0.0"

# GitHub par aapki repository (project folder) ka jo exact naam hai
REPO_NAME = "End-to-end-ML-Project"

# Aapka GitHub username
AUTHOR_USER_NAME = "entbappy"

# Main folder/package ka naam jo install hoga (src/mlProject)
SRC_REPO = "mlProject"

# Author/Developer ka email ID taaki log queries ke liye contact kar sakein
AUTHOR_EMAIL = "entbappy73@gmail.com"


# setuptools.setup() function jo package ki saari details ko configures aur build karta hai
setuptools.setup(
    # Package ka naam jo pip show ya pip list me dikhega
    name=SRC_REPO,
    
    # Package ka current version (jo upar define kiya hai: "0.0.0")
    version=__version__,
    
    # Package banane wale ka naam
    author=AUTHOR_USER_NAME,
    
    # Author ka contact email
    author_email=AUTHOR_EMAIL,
    
    # Package ki ek choti si/one-line description
    description="A small python package for ml app",
    
    # Package ka detailed description (jo humne README.md se read kiya tha)
    long_description=long_description,
    
    # Detailed description kis format me hai? Humne Markdown (.md) format bataya hai
    long_description_content="text/markdown",
    
    # Project ke code ka main GitHub Link (Home page URL)
    url=f"https://github.com/{AUTHOR_USER_NAME}/{REPO_NAME}",
    
    # Extra links, jaise issue tracker jahan log bugs report kar sakte hain
    project_urls={
        "Bug Tracker": f"https://github.com/{AUTHOR_USER_NAME}/{REPO_NAME}/issues",
    },
    
    # Python ko batata hai ki hamara sara main code/packages 'src' directory ke andar rakha hai
    package_dir={"": "src"},
    
    # 'src' folder ke andar jitne bhi automatic packages (jin folders me __init__.py hai) hain, unhe dhoondh kar register karta hai
    packages=setuptools.find_packages(where="src")
)

