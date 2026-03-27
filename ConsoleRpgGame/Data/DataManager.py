import json
from pathlib import Path

class DataManager:
    loadedData = {}
    @staticmethod   
    def loadStartFile():
        dataFolder = Path(__file__).resolve().parent.parent / "JsonData"

        for file in dataFolder.glob("*.json"):
            with open(file, "r", encoding="utf-8") as f:
                try:
                    data = json.load(f)
                    fileName = file.stem
                    DataManager.loadedData[fileName] = data
                    print(f"Loaded {fileName}")
                except Exception as e:
                    print(f"Error {file.name}: {e}")
