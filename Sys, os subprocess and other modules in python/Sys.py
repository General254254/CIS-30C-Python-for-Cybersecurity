import os1
import sys
print(f"Version: {sys.version}")
print(f"Platform {sys.platform}")
print(sys.stdout.write("writing in standard output"))
print("system encoding", sys.getfilesystemencoding())
print("default encoding", sys.getdefaultencoding())
print("path environment variables", sys.path)