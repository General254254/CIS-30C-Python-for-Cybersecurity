import os
import zipfile

os.mkdir("Example1")
print("Creating zip file example")

zf = zipfile.ZipFile("Example1/Example1.zip", 'w')
for dirname, subdirs, files in os.walk("Example1"):
    zf.write(dirname)
    for filename in files:
        zf.write(os.path.join(dirname, filename))

zf.close()
print(dirname)