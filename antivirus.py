import os
import hashlib
import shutil


def get_file_hash(filepath):
    hasher = hashlib.md5()

    with open(filepath, 'rb') as f:
        data = f.read()
        hasher.update(data)

    return hasher.hexdigest()


def load_signatures():
    with open('signatures.txt', 'r') as f:
        signatures = f.read().splitlines()

    return signatures


def quarantine_file(path):
    if not os.path.exists('quarantine'):
        os.mkdir('quarantine')

    shutil.move(path, 'quarantine/')
    print("Moved to quarantine:", path)


def scan_folder(folder):

    signatures = load_signatures()

    for file in os.listdir(folder):

        filepath = os.path.join(folder, file)

        if os.path.isfile(filepath):

            file_hash = get_file_hash(filepath)

            if file_hash in signatures:
                print(file, "→ MALICIOUS ❌")
                quarantine_file(filepath)

            else:
                print(file, "→ Safe ✅")


scan_folder('test_files')
