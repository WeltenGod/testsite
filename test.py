#!/usr/bin/env python3

import os
import sys

def main():
    print("Initiating system shutdown...")
    # Using os.system to call the shutdown command
    # Assuming the user running this has sudo privileges as requested
    os.system("sudo shutdown now")

if __name__ == "__main__":
    main()
