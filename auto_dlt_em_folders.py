import os
import stat

folder_path = "C:/Users/ravir/Downloads/test"

def remove_readonly(func, path, _):
    os.chmod(path, stat.S_IWRITE)
    func(path)

for root, dirs, files in os.walk(folder_path, topdown=False):
    for d in dirs:
        full_path = os.path.join(root, d)
        try:
            if not os.listdir(full_path):
                os.rmdir(full_path)
                print("Deleted:", full_path)
        except PermissionError:
            print("Skipped (in use):", full_path)

print("Cleanup done!")