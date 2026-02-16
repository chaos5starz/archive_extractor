import zipfile

def extract_archive(path , dest_dir) :
    with zipfile.ZipFile(path , "r") as archive:
        archive.extractall(dest_dir)

if __name__ == "__main__" :
    extract_archive()