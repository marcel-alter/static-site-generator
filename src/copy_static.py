import os
import shutil

def copy_static(source_dir_path, dest_dir_path, first=True):
    if os.path.exists(source_dir_path):
        if first:
            if os.path.exists(dest_dir_path):
                shutil.rmtree(dest_dir_path)
    else:
        raise Exception("source dir doesn't exist")
         
    if not os.path.exists(dest_dir_path):
        os.mkdir(dest_dir_path)
    for foo in os.listdir(source_dir_path):
        foo_path = os.path.join(source_dir_path, foo)
        print(f" * {foo_path} -> {os.path.join(dest_dir_path, foo)}")
        if os.path.isfile(foo_path):
            shutil.copy(foo_path, os.path.join(dest_dir_path, foo))
        else:
            copy_static(foo_path, os.path.join(dest_dir_path, foo), False)






def list_dir(source):
    return os.listdir(source)



#print(list_dir("/home/haku/workspace/github.com/marcel-alter/static-site-generator/static/images"))
