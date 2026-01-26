import sys

from sample.svc import svc
from sample.toolbox_app import ToolboxApp


# --------------------
## mainline
def main():
    app = ToolboxApp()
    app.run()
    sys.exit(svc.rc)


# --------------------
if __name__ == '__main__':
    main()
