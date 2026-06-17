import os
import uuid


class RenameFiles:
    def __init__(self, filesLocation, fileExtensions):
        self.filesLocation = filesLocation
        self.fileExtensions = fileExtensions

    def responseGenerator(self, statuscode, message):
        return {"status": statuscode, "message": message}

    def listFiles(self):
        try:
            filesFound = os.listdir(self.filesLocation)
            return self.responseGenerator(200, filesFound)
        except:
            return self.responseGenerator(500, "Directory not found")

    def renameFiles(self, foundFiles):
        for file in foundFiles:
            fileComponents = file.split(".")
            if (len(fileComponents) < 1 or fileComponents[-1].lower() not in self.fileExtensions):
                continue

            fileExtension = fileComponents.pop()
            oldfilename = f"{''.join(fileComponents)}.{fileExtension}"
            newFilname = f"{str(uuid.uuid4()).replace("-", "")}.{fileExtension}"

            oldFileLocatedAt = os.path.join(self.filesLocation, oldfilename)
            newFileLocatedAt = os.path.join(self.filesLocation, newFilname)

            try:
                os.rename(oldFileLocatedAt, newFileLocatedAt)
                print(f"{oldfilename} renamed to {newFilname}")
            except Exception as e:
                print(f"{oldfilename} could not be renamed, error {e}")

        return self.responseGenerator(200, "Task Completed\n")

    def handler(self):
        foundFiles = self.listFiles()
        if (not foundFiles['status'] == 200):
            return foundFiles['message']

        renamingFiles = self.renameFiles(foundFiles['message'])
        return renamingFiles['message']


fileLocation = "C:/Desktop/Python/Scripts/rename-files/files/"
fileExtensions = ['jpg', 'png', 'mp3', 'pdf']
renameFiles = RenameFiles(fileLocation, fileExtensions)
output = renameFiles.handler()
print(output)
