
from pathlib import Path
import shutil


folder = Path("python _practice")


if folder.exists() and folder.is_dir():

    for file in folder.iterdir():

        if file.is_file():

            
            extension = file.suffix.lower()

            if extension:
                
                target = folder / extension.replace(".", "")
            else:
                target = folder / "others"

            
            target.mkdir(exist_ok=True)

            
            shutil.move(str(file), str(target / file.name))

            print(f"{file.name} moved to {target}")

else:
    print("Folder does not exist!")