#This is used to run an update on the philosophy data
import sys
sys.path.insert(1,'/SmartMirrorMK1') #Grabs the path so modules can be imported
import database

def main():
    database.philosophy_insertion() #Used to update the data in the philosophy table.

if __name__ == "__main__":
    main()